# Cross-repository content ownership

Maintain one authoritative location for each substantive topic. Links and brief navigation descriptions are permitted; do not copy full tables, definitions, checklists or lifecycle descriptions across repositories.

| Topic | Canonical owner |
| --- | --- |
| AI security architecture, threat models, preventive controls | [AI Cyber Shield](https://github.com/yuval14/Artificial-Intelligence-Cyber-Shield/blob/master/Frameworks/AI-Agent-Security.md) |
| Agent risk taxonomy | [AI Cyber Shield](https://github.com/yuval14/Artificial-Intelligence-Cyber-Shield/blob/master/AI-Agent-Security/AI-Agent-Threat-Matrix.md) |
| Agent control and monitorability evaluation | [AI Cyber Shield](https://github.com/yuval14/Artificial-Intelligence-Cyber-Shield/blob/master/AI-Agent-Security/Agent-Monitoring-and-Control-Evaluation.md) |
| AI-enabled threat landscape and covert-use patterns | [AI Cyber Shield](https://github.com/yuval14/Artificial-Intelligence-Cyber-Shield/blob/master/Threat-Landscape/Covert-Use-of-AI-in-Offensive-Cyber-Operations.md) |
| ATHF and ADEF operational lifecycle | [Detection Engineering](Threat-Hunting-Frameworks/Agentic-Threat-Hunting-and-Detection-Engineering-Frameworks.md) |
| Operational assessment of adversarial AI involvement | [AIDAF](AIDAF-Adversarial-AI-Detection-and-Assessment-Framework/README.md) |
| Detection and hunting scenarios | [AIDAF catalog](AIDAF-Adversarial-AI-Detection-and-Assessment-Framework/AI-Enabled-Detection-and-Hunting-Catalog.md) |
| Detection quality, validation and health | [Detection Assurance](Detection-Assurance/README.md) |
| Operational SOC / MCP detection crosswalk | [Agentic SOC detection](Agentic-SOC-Detection/README.md) |
| OT/ICS detection | [OT/ICS detection](OT-ICS-Detection/README.md) |

| Published hunting methodology directory | [Detection Engineering](Threat-Hunting-Frameworks/README.md) |
| Machine learning for threat hunting | [Cyber Attribution](https://github.com/yuval14/Cyber-Attribution/blob/main/Threat-Hunting/Threat-Hunting-Machine-Learning-Algorithms.md) |
| Structured analytic techniques | [Cyber Attribution](https://github.com/yuval14/Cyber-Attribution/blob/main/Frameworks/Investigation-Techniques.md) |
| Source and evidence evaluation | [Cyber Attribution](https://github.com/yuval14/Cyber-Attribution/blob/main/Frameworks/Source-and-Evidence-Evaluation.md) |
| CTI and attribution analytical frameworks | [Cyber Attribution](https://github.com/yuval14/Cyber-Attribution/blob/main/Frameworks/Intro-to-Cyber-Threat-Intelligence.md) and [frameworks](https://github.com/yuval14/Cyber-Attribution/blob/main/Frameworks/Cyber-Attribution-Frameworks.md) |
| Attribution research datasets | [Cyber Attribution](https://github.com/yuval14/Cyber-Attribution/blob/main/Research-Data/README.md) |

External standards remain authoritative for their own definitions. Before adding a resource, search both repositories, identify the owner, update the canonical file and add a link elsewhere. Never claim that a proposed detection has been validated unless test evidence is available.

## Automated governance

The [quality workflow](.github/workflows/quality.yml) checks both repositories on Detection Engineering pushes and pull requests, on Mondays at 05:23 UTC, and on manual dispatch. The cross-repository audit checks inline Markdown link targets and flags substantial English lexical overlap between sections. It cannot establish semantic equivalence, verify every anchor or external URL, or determine canonical ownership automatically. Review candidates manually against the ownership table; do not delete material based solely on a score. Reports are available in the workflow artifacts.

The Sigma baseline checker validates YAML structure, duplicate keys, UUIDs, and basic metadata. Passing these checks does not imply Sigma specification compliance, backend compatibility, or detection effectiveness.
