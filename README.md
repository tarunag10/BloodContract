# BloodContract

Computational contract intelligence. Compare explicit clause records and follow their relationships.

An independent experimental CodeCounsel engineering tool written in [Blood](https://github.com/anomalyco/blood). No LLM, external API, database or network connection is required for analysis.

## Implemented in v0.1.0
- Clause graph from explicit references
- Structural clause diff (added, removed, modified)
- Transitive reverse impact across versions
- Missing/ambiguous clause references and defined terms
- Explicit unresolved placeholders

## Implemented in v0.2.0

Numbered plain-text clause parsing; explicit clause graph/diff/impact; protected changes; candidate obligations, exceptions/conditions, precedence; unused discovered definitions.

Every tool now provides local MCP stdio transport using upstream Blood MCP packages, with two available tools: `analyze` and `advanced`.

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

Both MCP tools accept one `payload` field containing a JSON-encoded domain input. The resulting text is JSON. See `examples/input.json` and `examples/advanced.json`; use the matching golden reports to verify output.

**Scope:** Numbered text and exact IDs are not general clause alignment or legal interpretation; definition/reference discovery and candidate labels are heuristic. It does not yet calculate contractual financial exposure, simulate legal outcomes, or identify every drafting defect.

The same binary supports the original v0.1.0 `analyze` input and output unchanged.

## Quick start

Install Blood 0.0.26 and Clang 16+ using the official upstream instructions. The manifest pins the compiler. Then:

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

## License

MIT. See [LICENSE](LICENSE). This is an independent project, not affiliated with Anomaly.

## Dependency graph export

Run `./bloodcontract graph examples/input.json > graph.dot` to export the explicit dependency graph. Render it with Graphviz (for example, `dot -Tsvg graph.dot -o graph.svg`). Graph outputs are based on the supplied references, including unresolved edges; consult the JSON diagnostic report.
