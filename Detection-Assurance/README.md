# Continuous Detection Assurance

## Scope and ownership

This directory is the canonical operational reference for detection coverage, validation, drift, failure monitoring and cost. It extends the existing [ADEF lifecycle](../Threat-Hunting-Frameworks/Agentic-Threat-Hunting-and-Detection-Engineering-Frameworks.md), without redefining FORGE or the [log-source confidence method](../Log-Source-Confidence-Scoring/README.md). AI security architecture and control evaluation remain in [AI Cyber Shield](https://github.com/yuval14/Artificial-Intelligence-Cyber-Shield/blob/master/AI-Agent-Security/Agent-Monitoring-and-Control-Evaluation.md).

| Topic | Canonical operational document |
| --- | --- |
| Coverage, ATT&CK strategies, Summiting the Pyramid | [Coverage engineering](Coverage-Engineering.md) |
| Detection-as-code, validation, portability and benchmarks | [Validation](Detection-as-Code-and-Validation.md) |
| Drift, telemetry reliability, detection failures and cost | [Continuous monitoring](Detection-Health-and-Drift.md) |
| Agentic SOC and protocol monitoring | [Agentic SOC detection](../Agentic-SOC-Detection/README.md) |
| OT/ICS | [ICS detection](../OT-ICS-Detection/README.md) |

These are proposed engineering practices, not an independently validated standard or evidence of production coverage. Existing rules retain their own status and validation requirements.

## External detection logic reference

- [Adversarial Detection Engineering (ADE)](Detection-as-Code-and-Validation.md#adversarial-detection-engineering-ade) - published taxonomy of detection logic bugs and false-negative risks.
