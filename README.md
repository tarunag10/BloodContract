# BloodContract

Computational contract intelligence. Compare explicit clause records and follow their relationships.

An independent experimental CodeCounsel engineering tool written in [Blood](https://github.com/anomalyco/blood). No LLM, external API, database or network connection is required for analysis.


## v0.3.0 workflow

Mutual unique best lexical alignment candidates (including renumbered clauses); original/changed text pairs; exact literal playbook checks; original dependency-impact report. It is not semantic alignment or a legal-risk score. Ambiguous matches remain unmatched. The adapter `scripts/codecounsel_pipeline.py` can run all six native tools from trusted server configuration without network access. Existing client applications must invoke this adapter only after their own tenant policy gates; it is not automatically enabled in ClausePilot.

```sh
blood build -o bloodcontract
./bloodcontract pro examples/pro.json
python3 scripts/local_ui.py ./bloodcontract
```

The browser UI binds only to 127.0.0.1, defaults to port 8765, and keeps the exact JSON text including 64-bit integers. It is intentionally a local review interface, not a hosted multi-tenant service. The native MCP server also exposes `pro`; existing `analyze` and `advanced` remain compatible.

### WebAssembly (WASI)

```sh
blood build bloodcontract.wasm.main --target wasm32-wasip1 -o bloodcontract.wasm
node --no-warnings scripts/wasi_run.mjs bloodcontract.wasm < examples/pro.json
```

The stdio-only WASI entry executes the same pure `pro` logic; external file and network adapters remain native/local. Requires a matching wasm-ld and Node.js with WASI support. It is not a browser-native WebAssembly UI.

**Limits:** Use structured clauses and literal policy checks. Text-token similarity is not evidence of legal equivalence; no generalized contract exposure or negotiated Track Changes generation.

## Implemented in v0.1.0
- Clause graph from explicit references
- Structural clause diff (added, removed, modified)
- Transitive reverse impact across versions
- Missing/ambiguous clause references and defined terms
- Explicit unresolved placeholders

## Implemented in v0.2.0

Numbered plain-text clause parsing; explicit clause graph/diff/impact; protected changes; candidate obligations, exceptions/conditions, precedence; unused discovered definitions.

The local MCP stdio transport uses upstream Blood MCP packages. The original workflows are `analyze` and `advanced`; v0.3 adds `pro`.

Supply before_text and after_text (one numbered clause per line, continuations retained) and protected_ids. Extract DOCX/PDF using BloodDocument first; a cross-tool integration script is provided.

```sh
blood pkg fetch
blood build -o bloodcontract
./bloodcontract advanced examples/advanced.json
./bloodcontract mcp
```

MCP client configuration (set the path to your built binary):

```json
{"mcpServers": {"bloodcontract": {"command": "/absolute/path/bloodcontract", "args": ["mcp"]}}}
```

MCP tools accept one `payload` field containing a JSON-encoded domain input. The resulting text is JSON. See `examples/input.json` and `examples/advanced.json`; use the matching golden reports to verify output.

**Scope:** Numbered text and exact IDs are not general clause alignment or legal interpretation; definition/reference discovery and candidate labels are heuristic. It does not yet calculate contractual financial exposure, simulate legal outcomes, or identify every drafting defect.

The same binary supports the original v0.1.0 `analyze` input and output unchanged.

## Quick start

Install Blood 0.0.28 and Clang 16+ using the official upstream instructions. The manifest pins the compiler. Then:

```sh
blood check
blood lint
blood test --engine vm
blood test --engine native
blood build -o bloodcontract
./bloodcontract analyze examples/input.json
bash scripts/smoke.sh ./bloodcontract
```

The command reads a caller-supplied UTF-8 JSON file (maximum 1 MiB; regular file, no final-component symlink) and writes a versioned JSON report. The engine limits each top-level record collection to 256 records and reports excess as an input-limit diagnostic. Invalid arguments return 2; invalid input or I/O fails. A report can contain diagnostics even when the command succeeds. Check all diagnostics before relying on results. 

## API

`analyze(Input) -> Report` is the pure Blood engine. `run_json(str)` decodes the input and encodes the report. The public structs in `src/model.blood` define the field names and types. See [input example](examples/input.json) and [architecture](docs/ARCHITECTURE.md).

## Limitations

This is an early preview, not a production legal decision system. Inputs are explicitly structured records or the documented limited extraction inputs; the tool does not infer legal meaning. No performance improvement has been claimed or measured. The Blood compiler is pre-alpha; do not use its unaudited cryptography or TLS in production. Use synthetic or authorised local files; do not commit client material.

## Roadmap
- [ ] DOCX/PDF extraction and stable clause alignment
- [ ] Reference/definition discovery with source coordinates
- [ ] Obligations, exceptions, precedence and supported conditional logic
- [ ] Clause similarity and financial exposure models

## Blood fleet

Part of the [BloodWorks](https://github.com/tarunag10/BloodWorks) Blood fleet — hub README, [catalog](https://github.com/tarunag10/BloodWorks/blob/main/catalog.json) and the generated [verification ledger](https://github.com/tarunag10/BloodWorks/blob/main/docs/FLEET_VERIFICATION.md).

<details>
<summary>All 30 Blood repositories</summary>

- [BloodWorks](https://github.com/tarunag10/BloodWorks) — hub: catalog, ledger, shared packages
- [Blood-AI-Switchboard](https://github.com/tarunag10/Blood-AI-Switchboard)
- [BloodAPI](https://github.com/tarunag10/BloodAPI)
- [BloodAgentOS](https://github.com/tarunag10/BloodAgentOS)
- [BloodBenchmark](https://github.com/tarunag10/BloodBenchmark)
- [BloodBrowser](https://github.com/tarunag10/BloodBrowser)
- [BloodBuild](https://github.com/tarunag10/BloodBuild)
- [BloodCache](https://github.com/tarunag10/BloodCache)
- [BloodCode](https://github.com/tarunag10/BloodCode)
- [BloodContextForge](https://github.com/tarunag10/BloodContextForge)
- [BloodContract](https://github.com/tarunag10/BloodContract)
- [BloodDB](https://github.com/tarunag10/BloodDB)
- [BloodDeploy](https://github.com/tarunag10/BloodDeploy)
- [BloodDocument](https://github.com/tarunag10/BloodDocument)
- [BloodDrive](https://github.com/tarunag10/BloodDrive)
- [BloodEvidence](https://github.com/tarunag10/BloodEvidence)
- [BloodFlow](https://github.com/tarunag10/BloodFlow)
- [BloodGit](https://github.com/tarunag10/BloodGit)
- [BloodInference](https://github.com/tarunag10/BloodInference)
- [BloodLegalLint](https://github.com/tarunag10/BloodLegalLint)
- [BloodObserve](https://github.com/tarunag10/BloodObserve)
- [BloodQueue](https://github.com/tarunag10/BloodQueue)
- [BloodReason](https://github.com/tarunag10/BloodReason)
- [BloodRegulatory](https://github.com/tarunag10/BloodRegulatory)
- [BloodResearch](https://github.com/tarunag10/BloodResearch)
- [BloodStudio](https://github.com/tarunag10/BloodStudio)
- [BloodTerminal](https://github.com/tarunag10/BloodTerminal)
- [BloodTest](https://github.com/tarunag10/BloodTest)
- [BloodTransaction](https://github.com/tarunag10/BloodTransaction)
- [BloodVector](https://github.com/tarunag10/BloodVector)

</details>

## License

MIT. See [LICENSE](LICENSE). This is an independent project, not affiliated with Anomaly.

## Dependency graph export

Run `./bloodcontract graph examples/input.json > graph.dot` to export the explicit dependency graph. Render it with Graphviz (for example, `dot -Tsvg graph.dot -o graph.svg`). Graph outputs are based on the supplied references, including unresolved edges; consult the JSON diagnostic report.
