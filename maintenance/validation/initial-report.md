# Validation history — 2026-12-03

[Original technical record](initial-report-2026-12-03.log) · [Initial HTTP results](initial-link-check.json)

The initial catalog contained 22 independent papers: 21 literature-note entries and CyberClear. Record matching covered 84 summary fields from the literature notes. ID, title and URL duplicate checks, full-entry formatting, and local path/anchor checks passed.

Four bibliographic follow-ups remained: AMER-RCL publication version, LogRAG authors and venue, LLM4Log journal version, and SteinerLog authors and full text. Date/version differences and the ANCHOR title prefix are documented in the [inventory](../../resources/inventory.md).

Of 46 external links, 42 returned successful HTTP responses, two returned HTTP 403, and two failed local TLS certificate-chain validation. The TRACE author PDF returned 404 and was replaced with its formal DOI; the old address remains in the bibliographic note. IEEE JavaScript challenges limited full-text access. HTTP success did not establish bibliographic or full-text correctness.

The computational-cost measurements lacked detection-accuracy validation. CAPTAIN stage totals differed from rounded components by 0.01s in some rows; ATLAS total wall time and per-epoch log times used different timing boundaries. These distinctions remain in [Experimental Measurements](../../experiments/README.md).

The technical record also includes the original directory layout, URL-access exceptions, citation checks and source-version investigation. Its statements describe the validation date above.
