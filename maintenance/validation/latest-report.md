# Validation records

[Public summary](../../VALIDATION.md) · [Command output](commands.log) · [HTTP results](link-check.json)

## Catalog and documentation

The catalog contains 22 independent papers, each with one full entry. Bibliographic fields, category assignments and research summaries are compared with the structured records. Generated indexes and local Markdown paths/anchors are checked separately.

The [original baseline](baseline.json) and [structural preservation check](preservation.json) record the catalog state on 2026-12-03. The [editorial audit](../editorial/audit.md) and [wording ledger](../editorial/paper-changes.json) distinguish subsequent prose changes from scientific changes. Full command output and migration history remain in the [dated technical log](refactoring-report-2026-12-03.log).

The documentation checks dated 2026-12-04 cover 20 tests, experimental numeric values and units, recorded environment configurations, and correspondence between paper entries and structured records. Earlier checks remain in the [2026-12-03 command log](commands-2026-12-03.log).

## Bibliographic and link evidence

AMER-RCL, LogRAG, LLM4Log and SteinerLog retain unresolved publication-version, authorship or full-text details. See the [bibliographic inventory](../../resources/inventory.md) for individual sources and notes.

The HTTP report dated 2026-12-03 records 42 successful responses out of 46 requests, two HTTP 403 responses and two TLS certificate-chain errors. These access results are historical; they are not a new network check. The [initial report](initial-report.md) retains the TRACE 404/DOI replacement and IEEE verification-page history.

HTTP response status, access to the intended content, bibliographic matching and verification of full-text results are separate evidence levels. Runtime and memory observations do not establish detection accuracy or full-scale deployment cost.
