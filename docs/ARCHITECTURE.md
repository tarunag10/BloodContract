# Architecture

- `src/model.blood`: typed JSON input, domain records and result contract.
- `src/engine.blood`: pure deterministic domain calculations; no host services.
- `src/main.blood`: bounded file intake, parsing, CLI and serialisation.
- `src/*_tests.blood`: unit, edge-case and JSON interface tests.
- `examples/input.json`: synthetic end-to-end fixture.

Report schema version is 1. Keep stable identifiers; array order is input order and deterministic. The engine never modifies a document, contacts a remote service, makes a legal determination or executes a transaction. Findings report observable or explicitly supplied facts. Exact matches are not evidence of substantive correctness.

The initial algorithms favour simple auditable comparisons. Pairwise scans and reachability loops can cost quadratic or greater time; measure and improve against real workloads before increasing input limits. No hidden shared repository dependency. Domain adapters should be separate from the pure engine.

## Planned extensions
- DOCX/PDF extraction and stable clause alignment
- Reference/definition discovery with source coordinates
- Obligations, exceptions, precedence and supported conditional logic
- Clause similarity and financial exposure models

## v0.2 API

- `advanced`: Numbered plain-text clause parsing; explicit clause graph/diff/impact; protected changes; candidate obligations, exceptions/conditions, precedence; unused discovered definitions.
- `mcp`: local stdio; no network server, no tool-side file access, no credentials.
- `package.lock`: release-pinned Blood library sources.

Numbered text and exact IDs are not general clause alignment or legal interpretation; definition/reference discovery and candidate labels are heuristic. It does not yet calculate contractual financial exposure, simulate legal outcomes, or identify every drafting defect.

## v0.3 architecture

Mutual unique best lexical alignment candidates (including renumbered clauses); original/changed text pairs; exact literal playbook checks; original dependency-impact report. It is not semantic alignment or a legal-risk score. Ambiguous matches remain unmatched. The adapter `scripts/codecounsel_pipeline.py` can run all six native tools from trusted server configuration without network access. Existing client applications must invoke this adapter only after their own tenant policy gates; it is not automatically enabled in ClausePilot.

Use structured clauses and literal policy checks. Text-token similarity is not evidence of legal equivalence; no generalized contract exposure or negotiated Track Changes generation.
