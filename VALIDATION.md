# Validation

| Check | Result |
|---|---|
| Validation date | 2026-12-03 (Asia/Shanghai) |
| Paper records | 22; titles, URLs, classifications, and all 88 summary fields preserved |
| Duplicate records / full entries | None; one complete entry per paper |
| Required metadata | All required fields present; four records retain bibliographic follow-ups |
| Internal Markdown links | Passed: local files and anchors resolve |
| Scripts and tests | Generation, metadata validation, local links, and 16 tests passed |
| Generated indexes | Current and deterministic; manual prose and paper notes preserved |
| Outstanding bibliography | AMER-RCL, LogRAG, LLM4Log, SteinerLog; see [inventory](resources/inventory.md) |
| External links | 42 of 46 returned successful HTTP responses; 2 blocked, 2 unverified |
| Known limitations | HTTP success does not establish bibliographic or full-text verification; research experiments were not rerun; GitHub CI has not run |

[Detailed report and command output](maintenance/validation/latest-report.md) · [External link results](maintenance/validation/link-check.json)
