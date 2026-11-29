# Agentic SOC and Protocol Detection Engineering

## Boundary with AI Cyber Shield

The canonical threat taxonomy, agent IAM, preventive architecture and control evaluation remain in AI Cyber Shield:
- [Agent threat matrix](https://github.com/yuval14/Artificial-Intelligence-Cyber-Shield/blob/master/AI-Agent-Security/AI-Agent-Threat-Matrix.md)
- [Agent identity and authorization](https://github.com/yuval14/Artificial-Intelligence-Cyber-Shield/blob/master/AI-Agent-Security/AI-Agent-Identity-Authorization-and-Accountability.md)
- [Agent monitoring and control evaluation](https://github.com/yuval14/Artificial-Intelligence-Cyber-Shield/blob/master/AI-Agent-Security/Agent-Monitoring-and-Control-Evaluation.md)
- [AI for cyber defense and agentic SOC frameworks](https://github.com/yuval14/Artificial-Intelligence-Cyber-Shield/blob/master/Frameworks/AI-for-Cyber-Defense-and-Agentic-SOC-Frameworks.md)

This page owns operational SOC detection contracts, not the threat descriptions or mitigation catalog. [AIDAF](../AIDAF-Adversarial-AI-Detection-and-Assessment-Framework/README.md) remains the reference for assessing AI involvement in external adversary activity. The existing [AI-enabled hunting catalog](../AIDAF-Adversarial-AI-Detection-and-Assessment-Framework/AI-Enabled-Detection-and-Hunting-Catalog.md) is not duplicated.

## Operational event contract

Collect independently attributable agent, workload and human identities; session, trace and parent IDs; action and tool identifiers; authorization decision and policy version; target resource classification; approval reference; timestamps; result and error category. For MCP and inter-agent calls, capture authenticated peer identity, server/tool version, request correlation and policy decisions. Do not log secrets or full prompt contents by default; use minimization and protected evidence retention.

## Monitoring scenarios

| Signal | Correlation / validation |
| --- | --- |
| SOC disposition without authorization | Join case status changes to immutable approval and policy records; distinguish approved automation |
| Untrusted input influencing case closure | Correlate input provenance, decision trace and disposition; require review rather than inferring intent |
| Unexpected tool or peer | Compare observed calls with approved inventory and scoped authorization; investigate version changes |
| Unauthorized delegation | Compare effective permissions and delegation records with approved scope |
| Continued action after revocation | Independently correlate revocation and later accepted actions; account for clock skew and in-flight work |
| Runaway processing | Compare execution count, retry rate and resource use with bounded workload baselines |
| Missing audit trace | Reconcile actions observed at independent resource boundary against agent traces |

Use authorized synthetic fixtures, expected alerts and benign counterexamples. A missing trace is not proof of compromise; a policy violation is not proof of malicious intent. Keep production responses under independent authorization.

## OWASP ASI detection crosswalk

The following table is a proposed monitoring crosswalk, not a reproduction of OWASP threat descriptions or a claim of validated coverage. Refer to the [official OWASP Top 10 for Agentic Applications 2026](https://genai.owasp.org/top-10-for-agentic-applications-2026/) and the canonical AI Cyber Shield threat matrix above for risk definitions.

| ASI | Required evidence / detection hypothesis |
| --- | --- |
| ASI01 | Approved task scope, input provenance, independently observed goal deviation |
| ASI02 | Tool authorization, actual invocation and resource effect |
| ASI03 | Effective identity, delegation chain and permission decision |
| ASI04 | Approved component inventory, version and integrity evidence |
| ASI05 | Execution approval and independent runtime event |
| ASI06 | Memory write provenance, authorization and integrity change |
| ASI07 | Authenticated peer, message correlation and access decision |
| ASI08 | Parent-child trace, retries and resource consumption |
| ASI09 | Approval identity, decision record and subsequent action |
| ASI10 | Revocation state, approved scope and independent resource activity |

Validate each hypothesis with authorized positive and negative cases; record gaps and false positives using [detection validation](../Detection-Assurance/Detection-as-Code-and-Validation.md).
