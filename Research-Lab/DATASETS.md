# Detection validation datasets

[Open interactive source directory](https://yuval14.github.io/Cybersecurity-Detection-Engineering/sources.html)

This catalog owns detection evaluation references only. For attribution research datasets see [Cyber Attribution](https://github.com/yuval14/Cyber-Attribution/tree/main/Research-Data). Do not copy external datasets or their metadata catalogs.

| Dataset | Origin | Intended use | Limitation |
| --- | --- | --- | --- |
| [OTRF Security Datasets](https://github.com/OTRF/Security-Datasets) | Controlled attack emulation and collected logs | Host and network replay | Scenario-specific labels; verify licenses and telemetry mapping |
| [Splunk Attack Data](https://github.com/splunk/attack_data) | Controlled emulation telemetry | Detection replay | Backend and scenario bias |
| [LANL cyber security data](https://csr.lanl.gov/data/) | Operational telemetry, anonymized | Authentication and baseline studies | Labels are incomplete; not AI-specific |
| [CICIDS2017](https://www.unb.ca/cic/datasets/ids-2017.html) | Controlled network testbed | Network detection benchmark | Flow-level labels do not establish host or agent activity |
| Local generated fixtures | Synthetic, rule-derived | Predicate smoke testing | Circular labels; not independent ground truth |

External resources are links, not claims that the datasets have been downloaded, licensed for redistribution, or validated against the existing rules. Record version, access terms, schema mapping, partition, labels and source hash before experimental use.

## Telemetry coverage and detection prerequisites

| Resource | Origin | Intended use | Limitation |
| --- | --- | --- | --- |
| [EDR Telemetry Project](https://www.edr-telemetry.com/) | Third-party community-maintained capability comparison; continuously updated | Identify candidate endpoint telemetry prerequisites for ATT&CK-aligned analytics, compare collection coverage and plan local validation | Capability ratings do not establish actual event collection, field completeness, detection effectiveness or prevention; verify product version, OS, configuration and pipeline health. Pending responses are unknown. |

Use the [upstream repository](https://github.com/tsale/EDR-Telemetry) and its [FAQ](https://www.edr-telemetry.com/faq) to interpret the comparison. Record the retrieval date, relevant product version, required events and fields, local collection tests, schema mapping, retention and ingestion health. Validate each detection against actual positive and negative test events before claiming coverage. This external capability reference is not a labeled event dataset or ground truth. The source is licensed under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/); only links and original research guidance are included here, not copied comparison data. No endorsement or warranty is implied.

For attribution-specific interpretation of evidence absence, see [evidence observability assessment](https://github.com/yuval14/Cyber-Attribution/blob/main/Frameworks/Source-and-Evidence-Evaluation.md#telemetry-coverage-and-evidence-observability).

## Third-party detection rule discovery catalog - Rulehound

| Resource | Access |
| --- | --- |
| Live Google Sheets catalog | [MITRE ATT&CK Detection Rules](https://docs.google.com/spreadsheets/d/1P47cptGeHkjCbmeWXQ7wiQavjTa6DgeZxRW9H6hC4sY/edit) |
| Excel format | [Download current catalog as XLSX](https://docs.google.com/spreadsheets/d/1P47cptGeHkjCbmeWXQ7wiQavjTa6DgeZxRW9H6hC4sY/export?format=xlsx) |
| User-supplied snapshot | `MITRE ATT&CK Detection Rules.xlsx` (29 November 2026; not redistributed here) |

The supplied workbook identifies itself as "Rulehound MITRE ATT&CK Detection Rules Catalog". Its Summary sheet reports a synchronization time of 2026-11-29 23:45:22 UTC and 11,973 unique rules; this is a third-party reported figure, not an independently verified rule count. The supplied snapshot SHA-256 is `8c72dc7e1ef5030d326934f33180f4a7ad6e3e43e3e7b0523fc4919d04af4354`. The live spreadsheet and current Excel export may differ from that snapshot; their availability and equivalence have not been independently verified.

**Classification:** External third-party aggregated rule metadata; possible research input for discovery, candidate identification and comparison. Not labeled telemetry, not ground truth, not an official MITRE catalog and not a validated benchmark dataset.

**Disclaimer:** The resource is provided by an independent third party and is referenced for informational and research purposes only, as available and without endorsement. The repository author and maintainers assume no responsibility for its accuracy, completeness, currency, availability, licensing, mappings, detection effectiveness or consequences of reliance, to the extent permitted by applicable law. Verify individual records against official rule repositories and the relevant ATT&CK version before research or operational use. Rights remain with the respective owners; the repository license does not extend to third-party content. No permission to redistribute the supplied workbook or underlying rules is asserted. The live source and Excel export are linked rather than copied, preserving one external source of record.

## External detection rule source directory

These 29 additional references are discovery and provenance sources, not independent labeled telemetry datasets. Rulehound is documented separately above. Counts from aggregators are deliberately not repeated because they are mutable and overlap. The following entries are candidate references from the source survey; exact licenses, availability, update timestamps, API entitlements and export behavior have not been independently verified. A public link does not establish permission to redistribute.

### Aggregated detection catalogs

| Source | Publisher or origin | Rule format / scope | Access or export route |
| --- | --- | --- | --- |
| [Detections.org](https://detections.org/) | Independent aggregator | Multiple rule formats | [Source index](https://detections.org/sources/); API/export not confirmed |
| [Detection Explorer](https://detectionexplorer.io/) | Independent open-source project | Multiple detection formats | [Source code](https://github.com/InfoSecJay/threat-detection-explorer); [API documentation](https://detectionexplorer.io/api/docs) |
| [Cross-Platform SIEM/EDR Detection Library](https://wahidhendrawan.github.io/Detection-Rules/) | Community project | Multi-platform | Web catalog; export not confirmed |
| [Sigma Rule Browser](https://sigma.controlassurance.com/) | Independent browser | Sigma | Web catalog; API/export not confirmed |

### Curated detection resource lists

| Source | Publisher or origin | Rule format / scope | Access or export route |
| --- | --- | --- | --- |
| [Awesome Detection Rules - DOGESEC](https://github.com/muchdogesec/awesome_detection_rules) | Community curated list | Multiple | Repository links |
| [Awesome Detection Rules - Jatrost](https://github.com/jatrost/awesome-detection-rules) | Community curated list | Multiple | Repository links |
| [Awesome Detection Engineering](https://github.com/nasbench/Awesome-Detection-Engineering) | Community curated list | Multiple | Repository links |
| [Awesome Threat Detection](https://github.com/0x4D31/awesome-threat-detection) | Community curated list | Multiple | Repository links |
| [Threat Detection Engineering Reference](https://github.com/erickatwork/threat-detection-engineering-reference) | Community curated reference | Multiple | Repository links |
| [Malware Mulligan](https://malwaremulligan.com/detections/) | Independent conversion catalog | Sigma and SIEM queries | Web interface; conversion fidelity not verified |
| [Recorded Future Detection Rules API](https://docs.recordedfuture.com/reference/detection-rules-search) | Commercial provider | YARA, Sigma, Snort | API; entitlement and terms apply |

### Primary detection rule repositories

| Source | Publisher or origin | Rule format / scope | Access or export route |
| --- | --- | --- | --- |
| [SigmaHQ](https://github.com/SigmaHQ/sigma) | SigmaHQ | Sigma | Git repository |
| [Elastic Detection Rules](https://github.com/elastic/detection-rules) | Elastic | EQL, KQL, Lucene | Git repository |
| [Elastic Protections Artifacts](https://github.com/elastic/protections-artifacts) | Elastic | YARA and behavioral rules | Git repository |
| [Splunk Security Content](https://github.com/splunk/security_content) | Splunk | SPL | Git repository |
| [Microsoft Sentinel](https://github.com/Azure/Azure-Sentinel) | Microsoft | KQL | Git repository |
| [Google SecOps Detection Rules](https://github.com/chronicle/detection-rules) | Google | YARA-L | Git repository |
| [Panther Analysis](https://github.com/panther-labs/panther-analysis) | Panther Labs | Python and rule metadata | Git repository |
| [Anvilogic Armory](https://github.com/anvilogic-forge/armory) | Anvilogic Forge | Detection analytics | Git repository |
| [Sublime Rules](https://github.com/sublime-security/sublime-rules) | Sublime Security | MQL | Git repository |
| [Falco Rules](https://github.com/falcosecurity/rules) | Falco project | Runtime rules | Git repository |
| [Wazuh Ruleset](https://github.com/wazuh/wazuh/tree/master/ruleset) | Wazuh | XML | Git repository |
| [Emerging Threats Open](https://rules.emergingthreatspro.com/open/) | Emerging Threats | Network IDS signatures | Rule distribution site |
| [Nextron Signature Base](https://github.com/Neo23x0/signature-base) | Nextron Systems project | YARA | Git repository |
| [ReversingLabs YARA Rules](https://github.com/reversinglabs/reversinglabs-yara-rules) | ReversingLabs | YARA | Git repository |
| [The DFIR Report Sigma Rules](https://github.com/The-DFIR-Report/Sigma-Rules) | The DFIR Report | Sigma | Git repository |
| [MITRE Cyber Analytics Repository](https://car.mitre.org/) | MITRE | Cyber analytics | Web catalog |
| [MITRE CTID Cloud Analytics](https://github.com/center-for-threat-informed-defense/cloud-analytics) | MITRE CTID | Cloud analytics | Git repository |
| [Chainguard osquery Defense Kit](https://github.com/chainguard-dev/osquery-defense-kit) | Chainguard | osquery | Git repository |

### Verification and research use

For each candidate rule, resolve the original publisher, stable identifier, source path and commit or release. Record retrieval date, content hash, applicable license, parser version, and the ATT&CK release. Validate extracted metadata against the original rule and distinguish publisher-provided mappings from researcher-inferred mappings. Compare normalized semantics only where the rule formats and telemetry are comparable. Treat missing or inaccessible records as unknown; do not infer detection effectiveness from rule counts. Refer to [coverage engineering](../Detection-Assurance/Coverage-Engineering.md) and [validation](../Detection-Assurance/Detection-as-Code-and-Validation.md) for the canonical evaluation methods.

### Third-party disclaimer

All external sources in this directory are supplied by third parties and linked for information and research only, without endorsement or warranty. To the extent permitted by applicable law, the repository author and maintainers assume no responsibility for accuracy, completeness, currency, availability, licensing, mappings, detection effectiveness or consequences of reliance. Verify source records, access terms and rights before research, operational use or redistribution. Rights remain with their respective owners; this repository's license does not cover external materials. No third-party rule files or catalogs are copied here.
