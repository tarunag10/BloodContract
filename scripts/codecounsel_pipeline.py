"""Opt-in local integration for CodeCounsel applications.
Explicit structured inputs; no network, credentials, authorisation or document mutation.
"""
import argparse,json,pathlib,subprocess,tempfile
ENGINES=("bloodcontract","blooddocument","bloodevidence","bloodregulatory","bloodreason","bloodtransaction")
def pipeline(binaries,inputs):
    if not inputs or set(inputs)-set(ENGINES) or set(inputs)-set(binaries):raise ValueError("unknown or unavailable engine")
    results={}
    with tempfile.TemporaryDirectory() as t:
        for engine,request in inputs.items():
            if set(request)!={"command","payload"} or request["command"] not in {"analyze","advanced","pro"}:raise ValueError("unsupported operation")
            raw=json.dumps(request["payload"],ensure_ascii=False,allow_nan=False).encode()
            if len(raw)>1048576:raise ValueError("input larger than 1 MiB")
            path=pathlib.Path(t)/"request.json";path.write_bytes(raw)
            output=subprocess.check_output([str(pathlib.Path(binaries[engine]).resolve()),request["command"],str(path)],timeout=30)
            results[engine]=json.loads(output)
    return {"status":"review_required","reports":results}
def main():
    p=argparse.ArgumentParser();p.add_argument("binaries");p.add_argument("inputs");a=p.parse_args()
    print(json.dumps(pipeline(json.loads(pathlib.Path(a.binaries).read_text()),json.loads(pathlib.Path(a.inputs).read_text())),ensure_ascii=False))
if __name__=="__main__":main()
