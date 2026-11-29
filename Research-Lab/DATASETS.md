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
