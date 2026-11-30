# Detection Engineering Research Lab

[Open quality observatory](https://yuval14.github.io/Cybersecurity-Detection-Engineering/quality.html) · [Browse research sources](https://yuval14.github.io/Cybersecurity-Detection-Engineering/sources.html)

Canonical research location for empirical detection validation, DCC evidence, portability and reproducibility. AI threat taxonomies and agent control evaluation stay in [AI Cyber Shield](https://github.com/yuval14/Artificial-Intelligence-Cyber-Shield); attribution datasets stay in [Cyber Attribution](https://github.com/yuval14/Cyber-Attribution). See [content ownership](../CONTENT-OWNERSHIP.md) and [detection assurance](../Detection-Assurance/README.md).

## Verified DCC baseline

Source: [GitHub Actions run 46323815533](https://github.com/yuval14/Cybersecurity-Detection-Engineering/actions/runs/46323815533), source commit 9971a4dab5f46f429a264673de8b240e782aeef2, upstream DCC commit 01037cbd7433f6adae3bb4c7ff3717fcc20ef2b1. [Machine-readable baseline](baseline.json) transcribes the official calculator console output, not an independent reimplementation.

- 46 unique rule files, 46 parsed by pySigma, 37 with ATT&CK candidate strategies.
- DCC scored 24/46; 22 unscored. 77 of 120 field occurrences matched scoring references.
- Robustness: 22 scored 1, two scored 3. Precision: three scored 1, fourteen scored 2, seven scored 3 (see JSON for authoritative individual records).
- 24 rules had one or more implementation matches; this is not a percentage of all possible implementations.

DCC scores are reference-based assessments, not empirical precision or recall. Missing scores are not zeros. The low robustness results suggest reviewing signal quality and telemetry mapping, without automatically changing rule logic or treating absent dictionary entries as defects.

## Research evidence layers

1. Existing structural and pySigma gates.
2. Official DCC output, including source versions and limitations.
3. Controlled predicate-level synthetic tests (not a production SIEM benchmark).
4. Backend conversion tests, then independently replay the same events in deployed backends before asserting semantic portability.
5. Regression against reviewed fixtures and rule fingerprints. Operational drift requires longitudinal real telemetry.

[Dataset catalog](DATASETS.md) | [Study protocol](STUDY-PROTOCOL.md) | [Quality dashboard](../quality.html)

All fixtures must be inert event records; no live attack execution. No fabricated production data or claimed real-world performance. Generated data derived from detection predicates are implementation tests, not independent estimates of classifier accuracy.
