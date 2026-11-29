# Proposed academic study: Continuous assurance of detection engineering

Status: research protocol, not a completed manuscript.

## Research questions

RQ1: How does static parsing success relate to reference-based DCC scoring availability?
RQ2: Which telemetry families exhibit scoring or mapping gaps?
RQ3: How stable are detection outputs across controlled fixtures, rule revisions and supported SIEM backends?
RQ4: How do independently labeled real or controlled datasets change estimates of detection performance?

## Design

Freeze rule and dataset commits, DCC reference version, pySigma/backend versions and fixture generation seeds. Report coverage, unsupported rules and missing scores separately. Do not infer malicious intent or AI involvement from a matched predicate alone. The first baseline is descriptive, not a causal or population-level study.

Use independent expert-reviewed fixtures and held-out data for empirical performance; partition by campaign/time where applicable. For event predicates, report TP, FP, FN, TN and confidence intervals at a declared unit of analysis. Correlations require grouped temporal sequences and backend-specific execution. Measure runtime on a declared environment, repeat trials, and document resource use.

Distinguish conversion success from semantic equivalence. Report unsupported operations, dropped fields, schema differences and window semantics. Drift requires repeated measurements under comparable conditions; source hash changes are only change indicators.

## Reproducibility

Preserve run IDs, commits, dependency versions, generated fixtures, result JSON, DCC output and exclusions. Follow the canonical [validation guidance](../Detection-Assurance/Detection-as-Code-and-Validation.md) rather than creating a second methodology. No hypothesis test or generalization is justified from rule-derived smoke tests alone.

## Candidate paper

Beyond Syntax Validation: A Continuous Assurance Framework for AI-Era Cybersecurity Detection Engineering.

Suggested sections: introduction, related work, research questions, methods, baseline results, independent evaluation, limitations, reproducibility, conclusion.
