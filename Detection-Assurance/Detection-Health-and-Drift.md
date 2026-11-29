# Detection Health, Drift and Failure Monitoring

A detection may remain enabled while its evidence pipeline becomes unreliable. Monitor independently of the detection being assessed. Reuse [log-source confidence scoring](../Log-Source-Confidence-Scoring/README.md); for agent control architecture consult [AI Cyber Shield](https://github.com/yuval14/Artificial-Intelligence-Cyber-Shield/blob/master/AI-Agent-Security/Agent-Monitoring-and-Control-Evaluation.md).

| Failure mode | Signal | Validation / response |
| --- | --- | --- |
| Source outage | Heartbeat, event freshness, ingestion volume | Compare with independent collector health; investigate missing coverage |
| Schema drift | Required field null rate, type changes | Replay contract fixtures; quarantine invalid mappings |
| Execution failure | Scheduler error, skipped run, query timeout | Confirm with engine audit logs; restore last known good rule |
| Suppression or disablement | Config change without matching approval | Verify change history and authorization; escalate |
| Behavioral drift | Changes in alert yield or labeled performance | Compare matched periods, account for workload and asset changes |
| Cost pressure | Query duration, bytes scanned, backlog | Assess cost per evaluated event and per validated incident |
| End-to-end blind spot | Missing synthetic canary alert | Trace collector, parser, engine, queue and case creation |

Use controlled non-malicious canaries. Independent heartbeat and synthetic testing must not rely exclusively on the same failing pipeline. Define an owner, expected cadence, baseline, SLO, alert route and recovery objective. Missing data means unknown, not zero risk.

Review precision and recall only with appropriate labels; alert volume alone cannot establish drift in effectiveness. Track time to detect and restore pipeline failure, delayed events, false-positive workload, and coverage lost during outage. Set thresholds empirically and record exceptions. Integrate results in the ADEF review record.
