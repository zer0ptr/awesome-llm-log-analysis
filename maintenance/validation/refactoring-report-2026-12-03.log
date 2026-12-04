# Refactoring validation report

Date: 2026-12-03 (Asia/Shanghai). [Public summary](../../VALIDATION.md).

## Inspection and baseline

The pre-refactoring repository contained 24 content/configuration files and 22 independent paper records. The existing all-in-one generator reported no errors before migration. Its generated pages, canonical JSON, link report, Git configuration, internal links, and research indexes were inspected before editing.

[baseline.json](baseline.json) records original titles, URLs, categories, metadata/summary hashes, and original file hashes. The full working snapshot was used for a before/after comparison and removed after validation; it is not a second editable catalog. [preservation.json](preservation.json) records the comparison result.

## Migration

| Existing file / responsibility | New location / action | Reason |
|---|---|---|
| `resources/papers.json` | `data/papers.json`, moved byte-for-byte | Sole canonical structured catalog |
| `resources/link-check.json` | `link-check.json`, with [initial-link-check.json](initial-link-check.json) retained | Current and historical HTTP evidence |
| Root detailed validation report | [initial-report.md](initial-report.md) | Preserve historical 403/404, TLS, URL changes, metadata investigation and initial measurement caveats |
| Root `VALIDATION.md` | Compact public table | Separate public status from detailed maintenance evidence |
| Tool table in `resources/README.md` | [tools/README.md](../../tools/README.md) | Research tool navigation; every original table row retained |
| Resource maintenance instructions | [CONTRIBUTING.md](../../CONTRIBUTING.md) | Keep maintenance workflow outside the homepage and tool list |
| `scripts/maintain.py` | Replaced by `generate_index.py`, `validate_metadata.py`, and shared `catalog.py` | Separate generation, metadata checks, and shared definitions |
| `scripts/check_external_links.py` | Replaced by `check_links.py` | Local errors and remote accessibility reported separately |
| Homepage | Short English introduction, category table, grouped paper bullets, and research links | Remove construction history, commands and repeated caveats |
| Category pages | Marked index regions; existing detailed entries untouched | Preserve manually maintained research notes during regeneration |

Obsolete active script/data paths were removed from current documents and code. They remain only as historical paths in this migration record, the initial archived report, and the baseline file manifest. No separate `references.json` was added: source provenance and verification notes are already represented by the catalog and generated [inventory](../../resources/inventory.md).

## Preservation comparison

| Item | Before | After | Comparison |
|---|---:|---:|---|
| Independent papers | 22 | 22 | Same complete objects, in the same order |
| Summary fields | 88 | 88 | Every string identical |
| Full entry bodies | 22 | 22 | Identical, including authors, venues, source notes and limitations |
| Primary / secondary assignments | Existing assignments | Same | No reclassification |
| Experiment record | Original | Same | Entire file unchanged, including all measurements |
| Benchmarks and datasets | Original | Same | Entire files unchanged |
| Tools | Original table | Same table | Navigation relocated; all project links and caveats retained |
| Git configuration | Original | Same | Exact content comparison |

The canonical JSON file was moved without rewriting its content. There is one active `papers.json`, under `data/`. The baseline contains hashes and bibliographic inventory, not a competing editable collection. No new papers, bibliographic corrections, scientific claims, or experiment results were introduced.

## Scripts, tests, and CI

Python 3.10+ and the standard library are sufficient. Local checks ran under Python 3.12.0. [Command output](commands.log) preserves exact output and exit codes for the final offline checks.

- `generate_index.py`: changes only explicitly marked index regions; `--check` reports drift without writing.
- `validate_metadata.py`: required fields, duplicate IDs/titles/URLs, URL structure, categories, full-entry consistency, summaries, and generated-index consistency.
- `check_links.py`: local paths/anchors and advisory external access; `--local-only` performs no network requests or external-report writes.
- Sixteen tests exercise real catalog data and intentionally invalid fixtures, duplicate full entries, missing links/anchors, remote response classes, deterministic regeneration, baseline preservation, and manual-content preservation.
- [GitHub Actions workflow](../../.github/workflows/validate.yml): configured for branch pushes and pull requests, Python 3.10, read-only repository permission, and offline checks. It has not been executed on GitHub; no publish, commit, or push was performed.

## Link evidence

The new external checker was executed against the current research documentation. Exact console output:

```text
python scripts/check_links.py
Local Markdown links: 159 checked; 0 errors.
External links (advisory): {"blocked-or-error": 2, "reachable": 42, "unverified": 2}
```

This local-link count was recorded before final report links were added; the final count appears in [commands.log](commands.log). Current external report timestamp: `2026-12-03T10:05:44.405726+00:00`. 42 of 46 requests returned HTTP success, 2 were blocked, 2 could not be verified, and 0 returned 404/410.

Historical reports preserve previous URL changes, including the TRACE PDF 404 and switch to its DOI. The current refactoring did not change any original paper URL.

| Evidence level | Meaning |
|---|---|
| HTTP success | An HTTP response was obtained, possibly including a verification page |
| Accessibility | Intended content could be accessed; challenge pages or blocked sites remain separate |
| Bibliographic verification | Title, authors, year and venue matched an authoritative source |
| Full-text verification | Specific mechanisms or numerical results checked against the actual paper |

Blocked or inaccessible pages are not evidence that a paper does not exist. IEEE JavaScript verification and publication access restrictions remain documented in [initial-report.md](initial-report.md). TLS verification was not disabled.

Current access exceptions:

- [https://doi.org/10.1145/3488932.3523261](https://doi.org/10.1145/3488932.3523261) — blocked-or-error; 403.
- [https://orbilu.uni.lu/bitstream/10993/68823/1/3597503.3608129.pdf](https://orbilu.uni.lu/bitstream/10993/68823/1/3597503.3608129.pdf) — unverified; <urlopen error [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: unable to get local issuer certificate (_ssl.c:1000)>.
- [https://orbilu.uni.lu/handle/10993/66011](https://orbilu.uni.lu/handle/10993/66011) — unverified; <urlopen error [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: unable to get local issuer certificate (_ssl.c:1000)>.
- [https://www.sciencedirect.com/science/article/pii/S0167404824006096](https://www.sciencedirect.com/science/article/pii/S0167404824006096) — blocked-or-error; 403.

## Bibliographic follow-ups

The pre-existing pending records are **amer-rcl, lograg, llm4log, steinerlog**. Their author, venue, publication-version and source-access limitations were preserved verbatim. [Inventory and source notes](../../resources/inventory.md) remain the detailed reference. This was a structural refactoring, not a new literature review.

## Final structure

```text
awesome-llm-log-analysis/
├── README.md, CONTRIBUTING.md, CITATION.cff, LICENSE, VALIDATION.md
├── papers/
│   ├── README.md
│   └── eight category pages
├── benchmarks/README.md
├── datasets/README.md
├── tools/README.md
├── experiments/README.md
├── resources/
│   ├── README.md
│   └── inventory.md
├── data/papers.json
├── scripts/
│   ├── catalog.py
│   ├── generate_index.py
│   ├── validate_metadata.py
│   └── check_links.py
├── tests/
│   ├── test_paper_records.py
│   ├── test_categories.py
│   └── test_markdown_links.py
├── maintenance/validation/
│   ├── latest-report.md
│   ├── link-check.json
│   ├── initial-report.md
│   ├── initial-link-check.json
│   ├── baseline.json
│   ├── preservation.json
│   └── commands.log
└── .github/workflows/validate.yml
```

## Remaining limitations

The four bibliographic follow-ups and external access restrictions remain open. Model experiments were not rerun, and their accuracy and full-scale cost are still unverified. The workflow is configured but awaits its first authorized GitHub run. All repository changes remain local; the official origin is unchanged.
