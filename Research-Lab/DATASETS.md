# Detection validation datasets

This catalog owns detection evaluation references only. For attribution research datasets see [Cyber Attribution](https://github.com/yuval14/Cyber-Attribution/tree/main/Research-Data). Do not copy external datasets or their metadata catalogs.

| Dataset | Origin | Intended use | Limitation |
| --- | --- | --- | --- |
| [OTRF Security Datasets](https://github.com/OTRF/Security-Datasets) | Controlled attack emulation and collected logs | Host and network replay | Scenario-specific labels; verify licenses and telemetry mapping |
| [Splunk Attack Data](https://github.com/splunk/attack_data) | Controlled emulation telemetry | Detection replay | Backend and scenario bias |
| [LANL cyber security data](https://csr.lanl.gov/data/) | Operational telemetry, anonymized | Authentication and baseline studies | Labels are incomplete; not AI-specific |
| [CICIDS2017](https://www.unb.ca/cic/datasets/ids-2017.html) | Controlled network testbed | Network detection benchmark | Flow-level labels do not establish host or agent activity |
| Local generated fixtures | Synthetic, rule-derived | Predicate smoke testing | Circular labels; not independent ground truth |

External resources are links, not claims that the datasets have been downloaded, licensed for redistribution, or validated against the existing rules. Record version, access terms, schema mapping, partition, labels and source hash before experimental use.

## Third-party detection rule discovery catalog - Rulehound

| Resource | Access |
| --- | --- |
| Live Google Sheets catalog | [MITRE ATT&CK Detection Rules](https://docs.google.com/spreadsheets/d/1P47cptGeHkjCbmeWXQ7wiQavjTa6DgeZxRW9H6hC4sY/edit) |
| Excel format | [Download current catalog as XLSX](https://docs.google.com/spreadsheets/d/1P47cptGeHkjCbmeWXQ7wiQavjTa6DgeZxRW9H6hC4sY/export?format=xlsx) |
| User-supplied snapshot | `MITRE ATT&CK Detection Rules.xlsx` (29 November 2026; not redistributed here) |

The supplied workbook identifies itself as "Rulehound MITRE ATT&CK Detection Rules Catalog". Its Summary sheet reports a synchronization time of 2026-11-29 23:45:22 UTC and 11,973 unique rules; this is a third-party reported figure, not an independently verified rule count. The supplied snapshot SHA-256 is `8c72dc7e1ef5030d326934f33180f4a7ad6e3e43e3e7b0523fc4919d04af4354`. The live spreadsheet and current Excel export may differ from that snapshot; their availability and equivalence have not been independently verified.

**Classification:** External third-party aggregated rule metadata; possible research input for discovery, candidate identification and comparison. Not labeled telemetry, not ground truth, not an official MITRE catalog and not a validated benchmark dataset.

**Disclaimer:** The resource is provided by an independent third party and is referenced for informational and research purposes only, as available and without endorsement. The repository author and maintainers assume no responsibility for its accuracy, completeness, currency, availability, licensing, mappings, detection effectiveness or consequences of reliance, to the extent permitted by applicable law. Verify individual records against official rule repositories and the relevant ATT&CK version before research or operational use. Rights remain with the respective owners; the repository license does not extend to third-party content. No permission to redistribute the supplied workbook or underlying rules is asserted. The live source and Excel export are linked rather than copied, preserving one external source of record.

