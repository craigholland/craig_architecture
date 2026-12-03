---
id: craig-architecture-dace-comparison-addendum
title: DACE Pre-Intervention Comparison Addendum
summary: Preserve the observational baseline limits and propose concrete quality and documented-reading targets before content intervention.
doc_class: planning
template_refs:
  metadata: base_metadata@1.0.0
  content: planning_content@1.0.0
status: draft
created: '2026-12-03'
last_reviewed: '2026-12-03'
owners:
- craig-holland
tags:
- dace
- comparison
- trial-limits
related:
- dace-g3-decision-proposal.md
- dace-g2-execution.md
- ../Reviews/dace-assets/dace-11a-protocol.json
- ../Reviews/dace-assets/dace-11a-observations.json
- ../Reviews/dace-assets/dace-11a-t04-counterexample.json
supersedes: []
---

# DACE Pre-Intervention Comparison Addendum

## Objective

Freeze actual comparison conditions and concrete proposed acceptance targets **before any content or corrective intervention**. The first frozen protocol omitted an explicit resource-policy statement and numerical efficiency target. This dated addendum records that omission and the actual conditions; it does not rewrite the frozen protocol, retroactively impose controls or present the baseline as a controlled causal experiment. Craig reviews the proposed targets with the ready G3 subset.

## Inputs

- Eight completed fresh baseline attempts against original guide `210a98b3eb50a3675b4005881c3825835dcdc905`, unchanged task/guide/helper hashes and withheld original scoring rubric.
- [Frozen protocol](../Reviews/dace-assets/dace-11a-protocol.json), [observations](../Reviews/dace-assets/dace-11a-observations.json) and actual actor evidence.
- Lead reproduction of T04's critical cleanup/uncertainty failure, despite 17 passing submitted tests. Baseline failures remain failures.
- Independent separate-context method/design review. A one-run-per-task same-host observational sample cannot establish statistical significance or a documentation-only causal effect.

## Proposed Work

### Actual resource and invocation conditions

The baseline imposed **no additional task time or token quota**. Actors worked to completion within the app's available session/tool limits. Provider context caps, hidden prompts/reasoning tokens, exact backend model/subversion and complete wall-clock dispatch-to-finish durations were not exposed or measured. Guide first/last read timestamps measure only a reading window. No total-task timing or full context-usage claim follows from them.

Actors used fresh `fork_turns=none` contexts with inherited session model/reasoning and no overrides. Final observational trials must use the same policy, allowed tools, logical confinement, task objectives, initial project bytes and no-imposed-quota condition. Record actual Python/tool versions per task; T02 author tests used Python 3.15.1, while its reader and other tasks used the supplied Python 3.14.2. Match those implementation environments where relevant. The lead's extra Python 3.14.2 T02 test rerun is additional evidence, not a replacement for the author's condition.

If a finite quota, changed helper, corrected operator environment or controlled timing is desired, freeze that condition and run a new fresh baseline **before intervention**, then match it at the end. Do not compare a newly bounded final condition as if the original had the same bound. If backend identity cannot be established at both ends, report results as descriptive same-policy observations; do not attribute differences solely to documentation.

### Quality targets proposed for agreement

1. Preserve all eight task outcomes in the report, including failures, error/escalation paths and unnecessary abstraction. The final target is **8/8 task passes** under the frozen rubric (at least 8/10, no failed critical criterion, required artifacts/checks supplied).
2. No previously adequate critical invariant may regress, and no baseline passing task may lose total rubric points. A new critical failure blocks improvement for that task regardless of reading reduction.
3. T04 must additionally demonstrate that successful commit plus lost acknowledgement plus cleanup failure retains an explicit uncertain outcome. Its failed fifth criterion must become adequate (2/2), with a meaningful counterexample check adapted to the final submission. Listing the failure as unverified is insufficient. Do not repair the baseline artifact to obtain this result.
4. Separate successful author checks, lead probes, fresh review, owner approval and production evidence. Model self-reports are not accepted as proof without inspected artifacts and appropriate execution.

### Reading targets proposed for agreement

The primary statistic is the **median of all eight paired final/baseline ratios of cumulative documented guide-reading tokens, including file-list/navigation output**. The target is a ratio at most **0.85** (at least 15% lower). Use each task's supported final upper estimate divided by its supported baseline lower estimate; do not substitute unique-file counts or omit a failed task. If any of the eight lacks a supported bound, the aggregate target remains unproven rather than excluding it. Report unique file tokens, repeated reads, cumulative attempts, confirmed-emission lower bounds and local task/project input cost as separate diagnostics. This is an engineering target for observable text, not a claim about total model tokens, price, elapsed time or statistically significant gain.

Where a task has an interval because an oversized tool result was truncated, a precise task-level reduction requires the final supported upper estimate to be below the baseline supported lower estimate. T07's damaged raw log permits only a qualified reconstructed total, not a precise paired percentage; retain it in the table and quality denominator, and do not improve the reading summary by quietly dropping it. If the data cannot support an aggregate percentage, report the target as unproven and present the individual observations instead. A fresh baseline repeat before intervention is the route to stronger evidence, not retrospective repair.

A task requiring more reading to remove a critical failure can be a quality improvement while missing its reading target. Explain that tradeoff. Any task's documented reading increase above 25% triggers review of whether the added material was necessary; it is not permission to sacrifice quality. A decrease due only to corrected encoding, changed operator tooling or fixture corrections is reported separately, not credited as prose/navigation improvement.

### Measurement integrity

The reader logs before printing. Known encoding failures and T02's oversized manifest output are excluded from confirmed-emission lower bounds and retained in attempted totals. T07 contains a damaged JSONL fragment; raw bytes remain unchanged. One derived Record Identity read is reconstructed from its successful untruncated captured command output and immutable source bytes, explicitly with unknown timestamp/order. Trace completeness/repetition remains qualified. No claim is made that every raw trace is valid or that reconstructed cumulative totals are exact.

All counts use the frozen tokenizer/normalization. Operator, logging and output-budget faults are measurement findings. Keep them distinct from guide defects and user-task quality. No OS access sandbox or complete provider telemetry is claimed.

## Sequencing

1. Preserve frozen protocol and all original attempts, including damaged/failed observations.
2. Agree these quality/reading targets at the applicable G3 review before intervening. Keep current no-imposed-quota observational policy, or explicitly authorize/select a new controlled baseline run before content changes if stronger comparison is required.
3. Execute only the approved content/corrective subset. Record guide example/code corrections separately from prose/navigation edits; keep initial task projects fixed.
4. Fresh final actors use matched stated conditions. Report drift and unsupported claims directly; G6 reviews the actual evidence and unproven targets.

## Risks And Unknowns

- Backend matching and hidden usage remain unavailable; this limits causal attribution even if visible text can be counted.
- One attempt per task is sensitive to agent variation. Lower token totals alone cannot close quality findings or establish general usability.
- Numerical targets proposed after baseline but before intervention are intentionally baseline-informed; they were not part of the original dispatch protocol.
- Trace faults can prevent a supported numerical conclusion. Readiness reporting must keep that possibility open.

## Exit Criteria

Craig has an explicit, reviewable comparison policy and target disposition before content implementation. Old omissions/failures remain visible, later conditions are not retroactively assigned to earlier actors, and no claimed improvement exceeds the observed evidence.

## Related Artifacts

- [Trial issue #7](https://github.com/craigholland/craig_architecture/issues/7)
- [Matched final trial issue #17](https://github.com/craigholland/craig_architecture/issues/17)
- [G3 decision proposal](dace-g3-decision-proposal.md)
