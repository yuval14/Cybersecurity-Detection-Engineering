# Detection-as-Code and Validation

Use the existing [ADEF journal and lifecycle](../Threat-Hunting-Frameworks/Agentic-Threat-Hunting-and-Detection-Engineering-Frameworks.md) as the system of record. This document specifies complementary acceptance evidence, not a new lifecycle.

## Acceptance gates

| Gate | Evidence |
| --- | --- |
| Syntax and schema | Parse YAML, verify unique IDs, validate against the applicable Sigma specification |
| Semantic review | Confirm selection, condition, time window, grouping, exclusions and field assumptions |
| Positive and negative fixtures | Labeled synthetic or authorized replay data, expected outcomes, provenance |
| Backend portability | Compare normalized event sets and alert outcomes for each intended backend; unsupported features fail explicitly |
| Regression | Replay fixed fixtures after rule, schema, parser or backend changes |
| Operational readiness | Named owner, tuning notes, review, rollback and independent approval |

The existing 46 Sigma files are candidates for assessment, not presumed validated. A generic YAML parse is not Sigma compliance or functional verification.

## Benchmark protocol

Freeze dataset version, time range, labels, rule commit, environment and operating point. Separate development and holdout sets by time or campaign where appropriate. Preserve benign hard negatives. Report TP, FP, FN, TN at a defined unit of analysis; precision = TP/(TP+FP), recall = TP/(TP+FN), FPR = FP/(FP+TN). Report undefined denominators as unavailable. Include detection latency, alerts per day and analyst workload. Do not combine event-level and incident-level metrics.

For graph-based detection, define typed entities and timestamped edges; validate joins and entity resolution independently. Compare against a non-graph baseline on the same holdout set. Measure incremental value and computational overhead.

## References

SigmaHQ. (2025). *Sigma rules specification (2.1.0).* https://sigmahq.io/sigma-specification/specification/sigma-rules-specification.html

SigmaHQ. (2025). *Sigma correlation rules specification (2.1.0).* https://sigmahq.io/sigma-specification/specification/sigma-correlation-rules-specification.html
