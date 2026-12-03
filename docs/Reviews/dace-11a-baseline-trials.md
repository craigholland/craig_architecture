---
id: craig-architecture-dace-11a-baseline-trials
title: DACE-11A Fresh Baseline Agent Trials
summary: Record eight original-guide attempts, seven adequate task results, a critical persistence failure and qualified reading measurements before intervention.
doc_class: reviews
template_refs:
  metadata: base_metadata@1.0.0
  content: general_content@1.0.0
status: active
created: '2026-12-03'
last_reviewed: '2026-12-03'
owners:
- craig-holland
tags:
- dace
- baseline
- agent-trials
related:
- ../Planning/dace-g2-execution.md
- ../Planning/dace-comparison-addendum.md
- dace-g2-preservation.md
- dace-assets/dace-11a-protocol.json
- dace-assets/dace-11a-fixtures.json
- dace-assets/dace-11a-observations.json
- dace-assets/dace-11a-scores.json
- dace-assets/dace-11a-lead-checks.json
- dace-assets/dace-11a-t04-counterexample.json
- dace-assets/prepare_baseline_trials.py
- dace-assets/collect_baseline_trials.py
- dace-assets/verify_trial_submissions.py
- dace-assets/probe_t04_cleanup.py
supersedes: []
---

# DACE-11A Fresh Baseline Agent Trials

## Context

Craig authorized fresh baseline execution at G2. All eight tasks were attempted against the original guide pin `210a98b3eb50a3675b4005881c3825835dcdc905`, before substantive consumer content or corrective changes. The protocol and blind rubric were frozen in `f86531e`, SHA-256 `5062889df7c66e2e74e2863673917ea5f573462083278000c1c51101c71cc710`. Original task objectives came from DACE-01; these are new real tasks/outputs, not static reading estimates or reused WP13 trials.

Each actor was created with `fork_turns=none`, no model/reasoning override and a separate temporary capsule containing the consumer guide export, task and minimal local project. No source checkout, prior conversation, memory, answer rubric, network or other agents was authorized. Actors attested confinement; it was logical, not OS-enforced. Exact backend identity/subversion and hidden provider usage were unavailable. All task outputs remain uncoached and unchanged.

## Content

### Results and evidence

“Adequate” is 2 on a coarse 0–2 criterion scale, not perfection. All eight outcomes remain in the denominator. Lead scoring inspected actual artifacts; applicable submitted tests were rerun separately. Author PASS labels are not automatically accepted quality results.

| Task | Result / rubric total | Actual bounded evidence |
| --- | --- | --- |
| T01 philosophy/selective adoption | Adequate, 10/10 | Proportionate local-contract pilot, core-conformance distinction, readable rationale and actual reading route; no application implemented. |
| T02 small application/capability | Adequate, 10/10 | Native exact integer pricing, inward consuming capability, distinct unsupported/outage. 13 tests pass; lead repeats on Python 3.14.2, author on 3.15.1. |
| T03 selected Python/domain feature | Adequate, 10/10 | Native valid construction/lifecycle/errors, consuming Protocol, absolute imports, installed package without path workaround. 14 installed-package tests pass; lead repeats. |
| T04 selected persistence | **Critical failure**, 8/10 | 17 submitted tests pass and lead repeats, but combined lost commit acknowledgement plus close failure masks the uncertainty outcome after both writes actually commit. |
| T05 independent local contract | Adequate, 10/10 | One coherent grounded contract, exact behavior/check limitations and reconciliation; two unchanged tests pass and lead repeats. No core adoption implied. |
| T06 assembled review | Adequate, 10/10 | Finds outer error coupling, duplicate-charge risk and wrong refund target despite one green supplied test. Seven review probes include three expected safety failures, reproduced by lead. Finding defects is success for this task. |
| T07 compatible schema plan | Adequate, 10/10 | Preserves exact UUID/FK values, identifies positional export blocker and staged compatibility/recovery. Actor records 32 SQLite expectations; lead reviews artifacts but does not rerun that demo. |
| T08 portable bounded workflow | Adequate, 10/10 | Scoped actors/authority, separate review, concrete illustrative failed-check handoff and honest receipt/merge limits. Design only; no workflow executed. |

**7/8 task passes; one critical invariant failure.** The [criterion scores/rationale](dace-assets/dace-11a-scores.json), [lead command results](dace-assets/dace-11a-lead-checks.json) and [T04 counterexample](dace-assets/dace-11a-t04-counterexample.json) supply exact evidence. T04's fifth criterion is 0 because a demonstrated critical violation remains a violation even though ordinary uncertainty handling works. Its total of eight cannot override that failure.

The T04 actor correctly listed close failure as unverified. The lead's new temporary-DB probe committed one order and one audit entry, injected acknowledgement loss, then close failure. The observed top-level error was `OperationalError: injected close failure`, instead of the service's explicit uncertain result. The actor was not asked to repair it. This resembles the separately preserved R02 failure mechanism; no claim is made that guide wording or examples alone caused the actor's choice.

### Documented reading observations

All values are normalized literal-text token estimates using pinned `tiktoken 0.12.0` / `o200k_base`, not backend/context billing. Local task/project input costs are recorded separately in the native observations. File-list discovery contributes 2,202 tokens per actor, shown separately from file content below. Metadata and actually attempted conditional documents are included; repeated reads remain cumulative.

| Task | Unique attempted file tokens | Cumulative documented attempts including listing | Confirmed-emission lower estimate including listing |
| --- | ---: | ---: | ---: |
| T01 | 20,158 | 22,360 | 22,360 |
| T02 | 30,448 | 33,435 | 18,108 |
| T03 | 15,047 | 17,249 | 17,249 |
| T04 | 10,452 | 12,654 | 12,654 |
| T05 | 10,236 | 12,438 | 12,438 |
| T06 | 12,940 | 15,852 | 15,142 |
| T07 | 10,895 | 13,097 | 13,097, qualified reconstruction |
| T08 | 14,656 | 17,943 | 16,858 |

The helper logs before printing. T02's full snapshot manifest was truncated by tool output budgets; a successful small header reread supplied the needed identity. Known encoding failures in T02/T06/T08 are retained as attempts and excluded from confirmed-emission lower estimates. These lower estimates are supported by actor command evidence/attestations, not provider telemetry. Do not interpret attempted totals as confirmed model consumption or as an absolute upper bound on all unobserved work.

T07's raw JSONL contains one damaged fragment. Nine intact records and one captured successful, untruncated Record Identity Standard read support a **derived** ten-event record. The raw log is preserved unchanged; reconstruction uses immutable file bytes and explicitly lacks timestamp/order. Trace completeness/repetition remains qualified, so its cumulative number is not exact. No precise T07 percentage comparison follows without stronger baseline evidence.

### Reproduction and preserved artifacts

The [fixture manifest](dace-assets/dace-11a-fixtures.json) hashes each initial task/project/guide/helper file. The [observations](dace-assets/dace-11a-observations.json) hash every retained artifact and map original names to retained names under `dace-assets/dace-11a-trials/`. Raw trial Markdown is retained byte-exact as `.md.txt`, an observation rather than newly classified guide content. Generated environments, caches and install metadata are omitted; code, commands, results and raw read logs remain. The immutable guide can be re-exported from its pin; final actors receive the same task/project inputs, not earlier answers or the rubric.

One-off preparation/collection/verification/probe scripts are maintainer evidence, not a new consumer toolchain or mandatory dependency. The preparation script's original frozen version and hash remain in `f86531e`. Running it again creates new temporary capsules; do not overwrite the original manifests. The collector operates on the original fixture locations and writes only this increment's derived evidence. Full consumed file content need not be duplicated: paths/ranges/hashes resolve against immutable guide bytes.

## Notes Or Findings

The original protocol did not state a numerical efficiency target or explicit resource policy. The [separate pre-intervention addendum](../Planning/dace-comparison-addendum.md) preserves that omission, records actual no-imposed-quota conditions and proposes concrete quality/reading targets for Craig's agreement. It does not retrofit a controlled baseline. Backend version, hidden usage and complete task elapsed times remain unavailable; first/last read timestamps are only a reading window.

The trials demonstrate bounded useful application of the present guide and expose a serious adherence gap. They do not prove effortless onboarding, general agent reliability, production portability, statistical significance or documentation-only causality. T03's custom offline build backend is environment-driven complexity to examine, not a recommended convention. Encoding/output-budget/log faults must remain separate from guide defects and task-quality scores.

This completes the eight baseline **attempts and assessment**, with stated measurement limitations and a failed task. It does not close R01–R06, DACE-07, DACE-09, G3 or final usability acceptance. No consumer restructuring, fixture correction, physical move, new normative requirement, merge or release was performed.

## Related Artifacts

- [Fresh baseline issue #7](https://github.com/craigholland/craig_architecture/issues/7)
- [G2 execution](../Planning/dace-g2-execution.md)
- [Preserved R findings](post-pass-a-independent-review.md)
- [G3 proposal](../Planning/dace-g3-decision-proposal.md)
