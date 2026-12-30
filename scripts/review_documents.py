"""Connect locally installed BloodDocument and BloodContract CLIs."""
import argparse,json,pathlib,subprocess,tempfile
p=argparse.ArgumentParser(description=__doc__)
p.add_argument("--document",required=True,help="path to blooddocument binary")
p.add_argument("--contract",required=True,help="path to bloodcontract binary")
p.add_argument("before",type=pathlib.Path);p.add_argument("after",type=pathlib.Path)
p.add_argument("--protect",action="append",default=[])
a=p.parse_args()
def extract(file):
    fmt=file.suffix.lower().lstrip(".")
    if fmt not in {"txt","docx","pdf"}:raise ValueError("unsupported format")
    return json.loads(subprocess.check_output([a.document,"extract",fmt,str(file)],timeout=60))
before,after=extract(a.before),extract(a.after)
data={"before_text":before["text"],"after_text":after["text"],"protected_ids":a.protect}
with tempfile.TemporaryDirectory() as d:
    f=pathlib.Path(d)/"review.json";f.write_text(json.dumps(data))
    result=json.loads(subprocess.check_output([a.contract,"advanced",str(f)],timeout=60))
print(json.dumps({"extraction_warnings":before["warnings"]+after["warnings"],"review":result},ensure_ascii=False))
