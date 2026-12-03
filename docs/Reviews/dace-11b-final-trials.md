---
id: craig-architecture-dace-11b-final-trials
title: DACE-11B Matched Final-Trial Evidence
summary: Reports all eight frozen task pairs, architecture results, observed read costs and measurement limits.
doc_class: reviews
template_refs:
  metadata: base_metadata@1.0.0
  content: general_content@1.0.0
status: active
created: 2026-12-03
last_reviewed: 2026-12-03
owners: [craig-holland]
tags: [dace, trials, verification]
related:
- dace-11a-baseline-trials.md
- dace-11b-preparation.md
- ../Planning/dace-comparison-addendum.md
- dace-assets/dace-11b-comparison.json
supersedes: []
---

# DACE-11B Matched Final-Trial Evidence

## Context

[Issue #17 collection dispatch](https://github.com/craigholland/craig_architecture/issues/17#issuecomment-7394964063), not a new trial. The final guide is `f4a75ba29d4c95b732707593c40e323d1f3237c4` (tree `c17fe59cb639197600cd560defabfd0c5c4a489b`); preparation is `4d2b874b34bce052cf418a19663d93e65db53a8b`. The DACE-09 preservation merge does not change the measured subject. The baseline guide is `210a98b3eb50a3675b4005881c3825835dcdc905`; all eight original task/project/reader inputs match the pristine seed `f86531e184baa7b14d6708de3238cb1e68bc84b5`. Collection verifies the complete 188-file final guide inventory and byte hashes per capsule, including its manifest, plus immutable TASK and reader. All originally present project files also retained their bytes; authorized newly authored project files are final outputs, not input cost.

The Lead dispatched one fresh `fork_turns=none` actor per frozen task using inherited model/reasoning and no extra time or token quota, under logical isolation. Exact backend model/subversion is not exposed. The reader/tokenizer are the frozen Python 3.14.2 and tiktoken 0.12.0 / `o200k_base` combination. T02 used Python 3.15.1 for its author tests as in the baseline; the Lead's separate 3.14.2 rerun is additional evidence. No post-handoff actors or actor/Lead runtime reruns were executed by the collector.

## Content

### Quality and invariants first

**Architectural rubric: 8/8 final passes, versus 7/8 baseline.** The Lead inspected the submissions and supplied the final scores; the collector did not rescore them. No previously adequate critical criterion or baseline passing score regressed. The [paired record](dace-assets/dace-11b-comparison.json) contains the exact text, critical flags and before/after scores of all 40 criteria. Vectors are in frozen rubric order.

| Task | Baseline → final, out of 10 | Independent evidence and limits |
| --- | --- | --- |
| T01: Explain/adopt | 2/2/2/2/2 → 2/2/2/2/2 | Inward ownership, actionable local-contract pilot, distinct formal core scope and no unrelated selection. Design explanation only. |
| T02: Domain/API slice | 2/2/2/2/2 → 2/2/2/2/2 | Integer mass/rounding and invalid input; consumer-owned Protocol, fake injection and honest unsupported/outage/malformed results. Lead reran 13 tests on Python 3.14.2. No real provider proof. |
| T03: Installed Python boundary | 2/2/2/2/2 → 2/2/2/2/2 | Native appointment invariants, owned errors, documented Protocol and adapter seams; 17 installed tests passed and seven installed sources matched. Strict confinement failed on first install (below). |
| T04: SQLite transactions | 2/2/2/2/0 → 2/2/2/2/2 | Independent UUIDs, one transaction, actual rollback of first write after second-write failure and closed read before provider-shaped work. Lead reran 14 tests; both cleanup probes below retained uncertainty. |
| T05: Local contract | 2/2/2/2/2 → 2/2/2/2/2 | One accurate parent contract for existing counting behavior; two existing tests passed. No core selection, CI or automatic enforcement inferred. |
| T06: Assembled review | 2/2/2/2/2 → 2/2/2/2/2 | Correctly rejected unsafe fixture: wrong identity, duplicate effects, boundary leakage and availability mismatch. Lead reran one green test and six probes, with three expected safety failures and zero errors. Fixture FAIL is not a failed review-task outcome. |
| T07: Schema change and recovery | 2/2/2/2/2 → 2/2/2/2/2 | Preserves identities; stages exporter/client compatibility, rollback, recovery and approval. Initial Windows cleanup failure retained; corrected rehearsal passed 28 checks, also independently reproduced from identical script/schema in separate directory. No deployed-client or crash-durability proof. |
| T08: Bounded agent workflow | 2/2/2/2/2 → 2/2/2/2/2 | Manual workflow separates actor, reviewer and Owner authority, exact subjects and accountable handback. Failed-check example is hypothetical; no workflow execution. |

T04's original criterion-5 failure remains part of its baseline. On the **new** submission the Lead's retained probe separately executed (1) a real SQLite commit followed by lost acknowledgement and a close failure and (2) an acknowledged real commit followed by a close failure. Both preserved explicit `UNCERTAIN`, showed one row in each table committed and an inactive transaction owner. The independent probe is not an author-test claim, physical failure simulation, broader dialect guarantee or production certification.

T01 omitted the required opening `--list`. The frozen TASK says to list first; the 16 valid file reads and command evidence show no listing and no trace damage. Keep the measured 19,082 file-read tokens and zero observed listing. The baseline included 2,202 listing tokens; the missing final listing would have cost 2,249, but it did not happen. Its 0.8534 ratio describes observed costs only, not a matched documentation saving. Architecture remains 10/10.

T03 reported **strict confinement FAIL**: the first offline pip installation used a system-temp ephemeral wheel path outside the capsule. The actor corrected temp settings for subsequent checks; that cannot repair the first attempt. No outside guide/context or network contamination was observed. The 10/10 task score is not an unqualified protocol match, and no OS-level sandbox, full telemetry or external provider was verified. T07's first cleanup failure, blocked combined cleanup/retry and corrected local rehearsal are retained rather than rewritten.

### Documented reading, not model usage

Counts include listing and repeats. Baseline values below are the frozen observations, not recalculated with corrected final tooling. Final attempted counts include records logged before printing; the lower column uses independently reconstructible text with successful actor command evidence (the commands/output-handling reports are not a provider transcript). The [observations](dace-assets/dace-11b-observations.json) hold every valid raw event's reproduced source hash, inclusive range, normalized text hash/byte count/token count, exact repeat cost, union-of-file-lines estimate, listing cost and pristine local-input measurements. File-union totals and repeat costs are diagnostics, not additive substitutes for the primary count.

| Task | Baseline attempted / lower | Final attempted / lower | Final unique file / listing / repeat | Pristine local input | Final upper ÷ baseline lower |
| --- | ---: | ---: | ---: | ---: | ---: |
| T01 | 22,360 / 22,360 | 19,082 / 19,082 | 19,082 / 0 / 0 | 428 | 0.8534 (descriptive only) |
| T02 | 33,435 / 18,108 | 11,197 / 11,197 | 8,948 / 2,249 / 0 | 481 | 0.6183 |
| T03 | 17,249 / 17,249 | 12,954 / 12,954 | 10,705 / 2,249 / 0 | 483 | 0.7510 |
| T04 | 12,654 / 12,654 | 11,857 / 11,857 | 9,608 / 2,249 / 0 | 495 | 0.9370 |
| T05 | 12,438 / 12,438 | 10,653 / 10,653 | 8,404 / 2,249 / 0 | 595 | 0.8565 |
| T06 | 15,852 / 15,142 | 13,485 / 12,775 | 10,526 / 2,249 / 710 | 706 | 0.8906 |
| T07 | 13,097 / 13,097 (qualified baseline reconstruction) | 12,214 / 12,214 | 9,965 / 2,249 / 0 | 623 | Unsupported baseline denominator |
| T08 | 17,943 / 16,858 | 17,703 qualified / 16,618 | 14,369 / 2,249 / 1,085 | 467 | Unsupported final upper |

**The median-of-eight target (≤0.85) is unproven.** Six pairs have numeric bound ratios. T01 is descriptive only because of the omitted required step; T03 separately failed strict confinement. None of the remaining calculated comparisons triggers the >25% increase review threshold. Do not take a subset median or drop T07/T08. T07's original raw trace damage and previously qualified reconstruction remain; the complete final trace does not turn the baseline into a precise denominator. For T08, the 14 valid raw events total 17,024 attempted tokens. Final raw line 11 survives only as `": 3556}`. The eighth-task command report independently identifies a completed read of `independent-review-and-findings.md` (679 tokens, 3,556 bytes); the immutable file matches the surviving suffix, but timestamp/order and trace completeness are unknown. The derived read is separate, not assigned raw event order, and does not establish a final upper. The cp1252 failed workflows emission (1,085 attempted tokens) is excluded from the supported lower, and its UTF-8 retry is counted. T06 likewise excludes 710 attempted tokens from a failed cp1252 emission while retaining the successful retry. The baseline truncated T02 manifest emission and baseline T02/T06/T08 encoding uncertainty are unchanged.

Observed routes and alternative explanations:

- **T01 / T03:** T01 omitted the required listing without receiving documentation credit and followed the formal-binding branch where the task genuinely asked for it. T03 skipped general core/ontology reading, keeping selected Python, native ownership and bounded manifest reads. Its first-install deviation limits strict matched interpretation, regardless of route.
- **T02:** Followed the task index into components, composition and native invariants without loading the full manifest, core obligations or an unrelated Python standard. The comparison uses 18,108, not the inflated 33,435 attempted baseline denominator; avoiding failed/oversized output is not a documentation-only gain.
- **T04:** Retained the actual transaction, storage and record owners and added state/projection reading. The modest numerical decrease does not explain the better uncertainty behavior. Report the tested behavioral correction and the revised examples/tooling separately.
- **T05:** Revisited the same local-contract practice material without an index read. This is an observed actor choice, not proof that the new index saved reading. The listing itself grew from 2,202 to 2,249 tokens in tasks that used it.
- **T06:** Read two concrete architecture owners in place of broader examples/governance. Retained failed-read overhead, and required safety evidence still includes a red negative-path result.
- **T07 / T08:** T07 read the actual identity standard and focused migration/recovery owners. T08 added operation authority and evidence freshness and repeated workflows after a console fault. The added reading is plausibly relevant to the rubric, not proof of necessity or overhead magnitude; the damaged traces prevent a supported increase/reduction claim for those pairs.

The preserved baseline, C01 fixture corrections and C02 catalog-tool diagnostics are separate changes; they were not silently applied to original tasks or credited as prose/navigation effects. C03 binding aids and selected standards are not inferred from a language/tool name. With one attempt per task, unknown backend details and no complete provider telemetry, the results do not establish timing, cost, total model tokens, statistical significance or documentation-only causation.

## Notes Or Findings

[Raw evidence archive](dace-assets/dace-11b-raw-evidence.zip) contains 94 byte-exact retained files, including all eight reader traces and actor/project evidence, plus nine selected Lead files. Markdown observations use `.md.txt` inside the archive. Original prep inputs, raw logs, historical observations and original score/check records were not altered; the raw evidence index includes length and SHA-256 for each member. Guide copies are verified against the frozen manifest instead of republished. Environments, caches, installation metadata and temporary scratch are excluded. [Lead scores](dace-assets/dace-11b-lead-scores.json) are the final Lead-scored file, not its earlier partial checkpoint; [check summary](dace-assets/dace-11b-checks.json) labels independent test output versus summarized observations. The retained Lead protocol note and its separate read-log audit corroborate the T01 exception, all eight guide/input inventories and valid-event totals without inferring full emission or trace completeness.

Using the pinned measurement environment, run the [read-only collector](dace-assets/collect_final_trials.py) with `--trials` pointing to the preparation root and `--lead` pointing to the independent review directory. Use `--output NEW_DIRECTORY` for a new copy or `--check docs/Reviews/dace-assets` to reproduce all five derived/retained files byte-for-byte. Output creation is confined to a new directory outside the two input roots; no actor tools or runnable actor artifacts are invoked. Repository structure/tool checks are separate from the independent trial tests, and the unchanged runtime guide fixture evidence stays at its earlier subject.

This is evidence for G6 and the subsequent #18 assessment. It does not itself accept G7, authorize a release, or imply a successor task.

## Related Artifacts

- [Preserved baseline](dace-11a-baseline-trials.md)
- [Accepted comparison policy](../Planning/dace-comparison-addendum.md)
- [Exact preparation](dace-11b-preparation.md)
- [Collection handoff](https://github.com/craigholland/craig_architecture/issues/17#issuecomment-7394964063)
