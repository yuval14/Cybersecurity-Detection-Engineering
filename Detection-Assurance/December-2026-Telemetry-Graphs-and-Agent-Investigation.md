# Telemetry graphs and agent incident investigation - December 2026

Last reviewed: 2027-01-01

| Source | Publication type | Defensive relevance and limitations |
| --- | --- | --- |
| [Bae, B. (2026). Cyber Kill Web: Graph analytics for security telemetry aligned with MITRE ATT&CK and reproducible evaluation](https://doi.org/10.1016/j.cose.2026.105085) | Computers & Security, 171, 105085; abstract reviewed | Methodology for constructing investigation graphs from disparate telemetry. Compare entity resolution, technique mapping, event provenance, trace reproducibility and false graph links. The abstract alone does not validate production performance. |
| [METR. (2026, December 1). Takeaways from practicing incident investigation](https://metr.org/notes/2026-12-01-takeaways-from-practicing-incident-investigation/) | Research organization practice note | Describes investigation lessons from unusual agent behavior during evaluations. Relevant to preservation of run traces, authorization and monitor evidence, and controlled replay. Practice observations do not establish prevalence or a general detection guarantee. |

## Suggested detection assurance criteria

- Preserve evidence provenance, timestamp quality, identity, tool/action and policy-decision fields.
- Distinguish observed events, inferred graph links and independently corroborated conclusions.
- Evaluate coverage, false correlations and missed events against approved controlled traces.
- Protect audit records and minimize sensitive content; human reviewers approve detection changes.

Related: [Detection-as-code and validation](Detection-as-Code-and-Validation.md), [Detection health and drift](Detection-Health-and-Drift.md), [AI agent detection research](../AIDAF-Adversarial-AI-Detection-and-Assessment-Framework/README.md).
