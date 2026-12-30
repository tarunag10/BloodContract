# Changelog

## 0.3.0

Mutual unique best lexical alignment candidates (including renumbered clauses); original/changed text pairs; exact literal playbook checks; original dependency-impact report. It is not semantic alignment or a legal-risk score. Ambiguous matches remain unmatched. The adapter `scripts/codecounsel_pipeline.py` can run all six native tools from trusted server configuration without network access. Existing client applications must invoke this adapter only after their own tenant policy gates; it is not automatically enabled in ClausePilot.

- Native and WASI pro entry; local browser interface; SDK and MCP parity.
- Synthetic workflow regression tests, explicit fail-closed bounds and comparative benchmark harness.


## 0.2.0

- Numbered plain-text clause parsing; explicit clause graph/diff/impact; protected changes; candidate obligations, exceptions/conditions, precedence; unused discovered definitions.
- Added native MCP stdio, advanced JSON command, fixtures and protocol smoke tests.

## 0.1.0 - initial preview

- Clause graph from explicit references
- Structural clause diff (added, removed, modified)
- Transitive reverse impact across versions
- Missing/ambiguous clause references and defined terms
- Explicit unresolved placeholders
