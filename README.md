# Cybersecurity Detection Engineering

![Detection Engineering research portal](Images/research-portal.svg)

[Open interactive explorer (GitHub Pages, when enabled)](https://yuval14.github.io/Cybersecurity-Detection-Engineering/) · [Responsible use](RESPONSIBLE-USE.md) · [AIDAF](AIDAF-Adversarial-AI-Detection-and-Assessment-Framework/README.md)


## Interactive research portals

| Portal | Canonical content |
| --- | --- |
| [Books and references](https://yuval14.github.io/Cybersecurity-Detection-Engineering/books.html) | [Bibliography](Books-and-References/README.md) |
| [Research sources](https://yuval14.github.io/Cybersecurity-Detection-Engineering/sources.html) | [Research Lab](Research-Lab/README.md) and [source directory](Research-Lab/DATASETS.md) |
| [Detection Quality Observatory](https://yuval14.github.io/Cybersecurity-Detection-Engineering/quality.html) | [Research baseline](Research-Lab/baseline.json) |

All portals read their canonical source files directly; no separate editable data catalog is maintained. GitHub Pages must be enabled for public access.

## Research at a glance

| Indexed resources | Sigma rule files | Resource families |
| ---: | ---: | ---: |
| 78 | 46 | 11 |

| Resource family | Files |
| --- | ---: |
| AI detection & assessment | 7 |
| Agentic SOC detection | 1 |
| Case studies | 2 |
| Correlation & rule guidance | 4 |
| Detection assurance | 4 |
| Governance | 7 |
| OT/ICS detection | 1 |
| Platform detections | 2 |
| Sigma rules | 46 |
| Telemetry confidence | 1 |
| Threat hunting | 3 |

Counts reflect the file inventory snapshot on December 1, 2026, excluding the root README and license. They do not represent tested coverage or production readiness. The explorer supports search, filtering, card and table views, and CSV/JSON metadata export. It attempts to load the current repository inventory and falls back to a bundled snapshot.

## Detection assurance and engineering resources

- [Detection Engineering Books and References](Books-and-References/README.md)

- [Continuous Detection Assurance](Detection-Assurance/README.md)
- [Coverage engineering and Summiting the Pyramid](Detection-Assurance/Coverage-Engineering.md)
- [Detection-as-Code, validation and benchmarking](Detection-Assurance/Detection-as-Code-and-Validation.md)
- [Detection health and drift](Detection-Assurance/Detection-Health-and-Drift.md)
- [Agentic SOC and protocol detection](Agentic-SOC-Detection/README.md)
- [OT/ICS detection](OT-ICS-Detection/README.md)
- [Cross-repository content ownership](CONTENT-OWNERSHIP.md)

AI security architecture, preventive controls and agent threat taxonomies are maintained in [AI Cyber Shield](https://github.com/yuval14/Artificial-Intelligence-Cyber-Shield).

## About

A practical, threat-informed repository for designing, validating, governing, and maintaining cybersecurity detections across their full lifecycle. It brings together detection engineering frameworks, Sigma rules, correlation logic, threat-hunting methodologies, log-source confidence assessment, and AI-enabled approaches for identifying conventional, AI-assisted, agentic, and autonomous adversary activity.

The repository extends beyond individual detection rules and includes:

- Detection Engineering Frameworks
- Sigma Rules
- Correlation Logic
- Detection Lifecycle Methods
- Threat Hunting Methodologies
- AI-Enabled Detection Frameworks
- Autonomous Cyber Agent Detection
- Detection Governance and Validation

---

## 🧠 Detection Philosophy

- **Behavior over indicators**
- **Threat-informed**, aligned with adversary TTPs
- **Context-aware**, leveraging correlation and enrichment
- **Defender-centric**, written for operational security teams
- **Lifecycle-managed**, with documented reasoning, validation, ownership, tuning, and retirement criteria
- **Evidence-based AI assessment**, separating observed behavior from claims of AI or autonomous-agent involvement

Where applicable, detections include:

- MITRE ATT&CK mappings
- Tuning guidance
- Known evasion considerations
- Data-source and schema assumptions
- Test evidence and lifecycle records
- AI involvement evidence level and alternative explanations
- Agent identity, containment, policy, and tool-call telemetry where available

---

## 🧪 Rule Quality Standards

Each detection rule should document:

- Detection purpose
- Required data sources
- Detection logic
- Expected false positives and tuning notes
- Suggested severity and confidence level
- ATT&CK mapping and coverage assumptions
- Required fields and schema dependencies
- Test cases and validation evidence
- Rule owner, approver, and review date
- Known blind spots, evasion paths, and retirement criteria

---

## 📚 Detection Engineering Resources

- [Threat Hunting Frameworks - published methodologies and cross-references](Threat-Hunting-Frameworks/README.md)
- [TaHiTI Threat Hunting Methodology](Threat-Hunting-Frameworks/TaHiTI-Threat-Hunting-Methodology.md)
- [MITRE TTP-Based Hunting](Threat-Hunting-Frameworks/MITRE-TTP-Based-Hunting.md)

- [Confidence Scoring for Log Sources](./Log-Source-Confidence-Scoring/README.md)
- [AIDAF - Adversarial AI Detection and Assessment Framework](./AIDAF-Adversarial-AI-Detection-and-Assessment-Framework/README.md)
- [Offensive Cyber Agent Detection-in-Depth](./AIDAF-Adversarial-AI-Detection-and-Assessment-Framework/Offensive-Cyber-Agent-Detection-in-Depth.md)
- [Covert AI-Enabled Offensive Cyber Operations](./AIDAF-Adversarial-AI-Detection-and-Assessment-Framework/Covert-AI-Enabled-Offensive-Cyber-Operations.md)
- [AI-Enabled Detection and Hunting Catalog](./AIDAF-Adversarial-AI-Detection-and-Assessment-Framework/AI-Enabled-Detection-and-Hunting-Catalog.md)
- [AI-Enabled Attack Case Studies](./AIDAF-Adversarial-AI-Detection-and-Assessment-Framework/case-studies/README.md)
- [AI Attack Correlation Catalog](./AIDAF-Adversarial-AI-Detection-and-Assessment-Framework/sigma/AI-ATTACK-CORRELATION-CATALOG.md)
- [Agentic Threat Hunting and Detection Engineering Frameworks - ATHF and ADEF](./Threat-Hunting-Frameworks/Agentic-Threat-Hunting-and-Detection-Engineering-Frameworks.md)
- [PEAK Threat Hunting Framework](./Threat-Hunting-Frameworks/PEAK-Threat-Hunting-Framework.md)
- [Sqrrl Threat Hunting Reference Model](./Threat-Hunting-Frameworks/Sqrrl-Threat-Hunting-Reference-Model.md)

AIDAF provides a dedicated assessment layer for determining whether and how an adversary may have used AI during a cyber operation. It evaluates AI operational roles, attack-stage involvement, observable evidence, operational contribution, confidence, and alternative explanations.

The offensive cyber agent detection-in-depth page translates 2026 IAPS research into an ecosystem-oriented detection model covering agent identifiers, agent honeypots, AI-assisted alert triage, standardized agentic alerts, cross-provider information exchange, containment events, and autonomous-agent threat assessment.

The covert AI-enabled operations research page examines threat evolution, concealment patterns, runtime model integration, agentic orchestration, trusted-infrastructure abuse, and defender evidence requirements.

The AI-enabled detection and hunting catalog now contains twenty operational scenarios, including sandbox escape, continued autonomous action after stop or revocation, agent deception engagement, autonomous resource acquisition, cross-target campaign sequencing, and agent-identity anomalies.

The ATHF and ADEF page presents a complementary workflow from a structured threat hunt to a governed production detection. ATHF uses the LOCK lifecycle for threat hunting, while ADEF uses the FORGE lifecycle to preserve detection reasoning, validation, governance, tuning, and review history.

---

## 🤖 Agentic Detection Engineering Principles

AI agents may assist with hypothesis development, repository cataloging, schema checking, rule drafting, test generation, ATT&CK mapping, overlap analysis, and lifecycle recommendations. They should not independently deploy, disable, suppress, or retire production detections.

Required safeguards include:

- Read-only access by default
- Human approval for material rule changes
- Prompt-injection defenses for external intelligence and untrusted content
- Complete provenance for prompts, tool calls, generated logic, evidence, and approvals
- Semantic, schema, and test validation beyond syntax checking
- Separation of duties and peer review
- Branch protection, signed changes, rollback, and kill-switch procedures
- Infrastructure-enforced egress and target boundaries for offensive-cyber model evaluations
- Independent monitoring of stop, deny, revocation, containment, and sandbox-boundary events

---

## ⚙️ Supported Platforms & Formats

- **YARA / YARA-L / YARA-L 2.0**
- **Sigma** (generic, SIEM-agnostic format)
- **Splunk SPL**
- **Elastic (KQL)**
- **Microsoft Sentinel (KQL)**
- **IBM QRadar (AQL)**
- Network telemetry (DNS, proxy, NetFlow)
- AI gateway, agent trace, sandbox, deception, policy-engine, and workload-identity telemetry

Sigma rules may be used as the **authoritative source**, with platform-specific rules derived from them where applicable.

---

## 🔗 Repository Location

Canonical repository:

`https://github.com/yuval14/Cybersecurity-Detection-Engineering`

For existing local clones, update the remote with:

```bash
git remote set-url origin https://github.com/yuval14/Cybersecurity-Detection-Engineering.git
git remote -v
```

---

## 📄 License

This project is licensed under the **GNU General Public License v3.0 (GPL-3.0)**.

By using, modifying, or distributing this software, you agree to the following key terms:

- You may use the software for any purpose, including commercial use
- If you distribute modified versions, you **must** make the source code available
- Derivative works **must** be licensed under GPL-3.0
- You may not impose additional legal or technical restrictions

See the `LICENSE` file for the full license text.

---

## 🚨 Disclaimer

This repository is provided **as-is** for defensive and research purposes.

- Rules may require environment-specific tuning
- Not all detections are production-ready by default
- AI-generated or AI-assisted rules require independent validation
- ATT&CK mappings do not by themselves demonstrate effective coverage
- Agentic or autonomous behavior does not by itself prove that AI caused the activity
- No warranty is provided, express or implied

---

## 🤝 Contributions

Contributions are welcome.

By submitting a contribution, you agree that your work will be licensed under **GPL-3.0**, consistent with this project.

Please:

- Follow the repository structure
- Document assumptions and limitations
- Avoid environment-specific hardcoding
- Include MITRE ATT&CK mappings where relevant
- Include test evidence and required data fields where feasible
- Preserve the rationale for material tuning and lifecycle changes

---

## 🎯 Intended Audience

- SOC Analysts
- Detection Engineers
- Threat Hunters
- DFIR Practitioners
- Security Researchers
- AI Security and Agent Security Teams

---

**Open, shareable detection logic strengthens collective defense - GPL ensures it stays that way.**

## December 2026 research update

- [Telemetry graphs and agent incident investigation](Detection-Assurance/December-2026-Telemetry-Graphs-and-Agent-Investigation.md) - Cyber Kill Web and METR investigation notes, with defensive evaluation criteria and limitations.

## Related research repositories

- [Artificial Intelligence Cyber Shield](https://github.com/yuval14/Artificial-Intelligence-Cyber-Shield)
- [Cyber Attribution](https://github.com/yuval14/Cyber-Attribution)
- [AI Security Tooling](https://github.com/yuval14/AI-Security-Tooling)
- [Managing the Cyber Frontline](https://github.com/yuval14/Managing-the-Cyber-Frontline)
- [Military Strategy Books](https://github.com/yuval14/Military-Strategy-Books)

[Research portfolio - Yuval Sinay](https://github.com/yuval14)
