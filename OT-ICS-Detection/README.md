# OT and ICS Detection Engineering

This operational reference extends general detection assurance to industrial environments. It does not replace engineering safety controls or site-specific risk assessment.

Use [MITRE ATT&CK for ICS](https://attack.mitre.org/matrices/ics/) and [Detection Strategies](https://attack.mitre.org/detectionstrategies/) as external reference points. Obtain plant-owner approval and favor passive observation. Avoid active testing against production controllers.

| Detection objective | Evidence | Required context |
| --- | --- | --- |
| Unexpected asset or communication | Passive network inventory and flow records | Approved topology and maintenance windows |
| Unauthorized engineering change | Engineering workstation and controller audit records | Approved change ticket and responsible engineer |
| Remote access outside policy | Gateway authentication, session and asset records | Vendor access approval and operational schedule |
| Loss of monitoring | Sensor heartbeat, collection freshness and source inventory | Independent health signal and network availability |
| Process anomaly | Historian and process telemetry | Engineer-reviewed operating modes, quality and safety constraints |

Validate in an isolated testbed or using authorized recorded traces; distinguish process faults, maintenance and cyber events. Do not automatically interrupt safety-critical processes based solely on a detection. Route findings through site-approved incident and safety procedures. Use the existing [assurance process](../Detection-Assurance/README.md) for evidence and regression tracking.
