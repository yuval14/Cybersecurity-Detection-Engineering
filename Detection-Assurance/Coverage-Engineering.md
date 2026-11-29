# Detection Coverage Engineering

## Reference methods

[MITRE CTID Summiting the Pyramid (2026)](https://ctid.mitre.org/projects/summiting-the-pyramid/) distinguishes implementation breadth from signal quality. Use its published methodology and tools rather than substituting a local score. [MITRE ATT&CK Detection Strategies](https://attack.mitre.org/detectionstrategies/) organize analytics; a technique tag is not evidence that a detection works.

## Operational workflow

1. Select behaviors relevant to protected assets and credible threat intelligence.
2. Record the ATT&CK release, technique, applicable detection strategy and analytic identifiers, and distinguish official mappings from analyst suggestions.
3. Enumerate behaviorally distinct implementations within the authorized test scope. Record which are observable, tested and successfully detected.
4. Assess telemetry using the existing [confidence-scoring method](../Log-Source-Confidence-Scoring/README.md).
5. Apply the upstream STP assessment where applicable; preserve its version, inputs, outputs and limitations.
6. Prioritize gaps by mission impact, threat relevance, telemetry feasibility and confidence in existing evidence.

## Evidence register

| Field | Required record |
| --- | --- |
| Rule and version | Stable ID, commit and backend |
| ATT&CK | Release, technique, strategy and analytic IDs, verified against official source |
| Behavior | Defined implementation family and applicability |
| Evidence | Log source, fields, test fixture, timestamp and result |
| Coverage state | Mapped, observable, tested, effective, or unknown |
| Quality | Upstream STP result if applicable; local measured precision and uncertainty separately |
| Decision | Owner, remediation, retest date |

Report implementation coverage as detected tested implementations / applicable implementations only when the denominator is established; also report tested / applicable and unknown separately. Never aggregate untested entries as successes. An ATT&CK heatmap is a navigation aid, not a validation result.

## References

Center for Threat-Informed Defense. (2026, September 10). *Summiting the Pyramid*. https://ctid.mitre.org/projects/summiting-the-pyramid/

MITRE. (n.d.). *Detection strategies*. https://attack.mitre.org/detectionstrategies/
