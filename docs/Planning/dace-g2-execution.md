---
id: craig-architecture-dace-g2-execution
title: DACE G2 Decision and Execution Record
summary: Record approved logical organization, pre-intervention baseline execution, preservation and the bounded Dot handoff.
doc_class: planning
template_refs:
  metadata: base_metadata@1.0.0
  content: planning_content@1.0.0
status: active
created: '2026-12-03'
last_reviewed: '2026-12-03'
owners:
- craig-holland
tags:
- dace
- execution
- g2
related:
- DACE-master-specification.md
- dace-execution-plan.md
- dace-02-information-architecture.md
- ../Reviews/dace-assets/g2-owner-approval.txt
- ../Reviews/dace-assets/dace-11a-protocol.json
- ../Reviews/dace-assets/dace-11a-fixtures.json
supersedes: []
---

# DACE G2 Decision and Execution Record

## Objective

Execute Craig's explicit G2 approval of **Option A: logical reorganization at existing paths**, recorded on 2026-12-03. DACE-02 is complete. The four logical layers, primary Architecture at a Glance route, central canon, independent practices and proportionate governance are approved design direction. Paths, IDs, ontology, core obligations and historical evidence remain unchanged. The [preserved approval](../Reviews/dace-assets/g2-owner-approval.txt) supplies the exact authorization; this record adds no architectural authority.

## Inputs

- At the original G2 preparation checkpoint, Craig had merged PR #19 and main was `d3b35c5ae08ba291e064c56b957e67be12c685df`. Its tree matched the reviewed preparation/design head `517bd89c786be4d94d1d26f43a8dc0577176c797`.
- Original guide and fixture pin: `210a98b3eb50a3675b4005881c3825835dcdc905`. No consumer source file changed between that pin and the G2 preparation.
- [Approved design](dace-02-information-architecture.md), [296-path map](dace-02-path-map.json), [issue structure](dace-execution-plan.md) and [historical registration snapshot](dace-issue-register.md).
- [Frozen trial protocol](../Reviews/dace-assets/dace-11a-protocol.json) and [initial fixture hashes](../Reviews/dace-assets/dace-11a-fixtures.json), frozen in commit `f86531e`. Protocol SHA-256: `5062889df7c66e2e74e2863673917ea5f573462083278000c1c51101c71cc710`.
- During execution, Craig merged PR #20 to main `588d7c60d70429e3d11e403100da1e221c585b18`; it adds only issue-register review annotations. The publication branch is rebased onto that main without changing its annotations. Original pre-dispatch commit `f86531e` is retained on `dace/11a-frozen-protocol`; rebasing the publication branch does not retroactively change the freeze subject.
- [Eight-attempt assessment](../Reviews/dace-11a-baseline-trials.md), [separate-context review](../Reviews/dace-g2-independent-review.md), [preservation checkpoint](../Reviews/dace-g2-preservation.md) and [integration checks](../Reviews/dace-assets/g2-integration-checks.json) are published in PR #22. All 201 Markdown checks, source/example/adoption/catalog checks and 71 tooling tests pass; that does not erase T04's critical task failure.

## Proposed Work

### Released scope and owners

| Work | Current release and exclusive ownership |
| --- | --- |
| DACE-02 #4 | Complete: Craig approved Option A. Codex records the decision; the comparison remains available with its original simulated alternatives. |
| DACE-11A #7 | Complete: PR #22 merged all eight attempts and the assessment; 7/8 adequate, with T04's critical failure preserved. No trial actor owns guide content. |
| DACE-09 #6 | Complete: additive preservation and source reconciliation merged in #33; historical content was not rewritten. |
| DACE-07 #5 | Complete: the corrected analysis-only PR #21 merged at the subject below; no canonical edits. |
| Corrections and root entry | C01-C03 merged separately; DACE-03's root orientation is complete in #26. |

The existing per-path workstream map remains the coordination baseline. Before a later content PR, its issue names the actual implementer and exact paths. DACE-03 owns the root introduction; DACE-08 owns docs task navigation; DACE-04 owns portable canon; DACE-05 owns practices/discovery; DACE-06 coordinates adopter governance; DACE-10 integrates mechanics. No overlapping authoritative edits or implied approval transfer.

### Baseline trial execution

All eight tasks run before substantive intervention. Each actor starts without chat history (`fork_turns=none`), receives only its task/capsule and reads the exported original consumer guide through a logging helper. The withheld rubric is frozen outside the capsules. Fixtures and prompts are separately hashed. Logical access restrictions are instructed and attested; there is no OS-enforced sandbox.

Record actual artifacts, tests, read traces/repeats, local fixture/contract costs, errors, omissions and criterion scores. The tokenizer is pinned `tiktoken 0.12.0`, `o200k_base`; normalized literal document reads are estimates of visible text, not provider usage. Backend model subversion and hidden token counters are not exposed. Use the same invocation policy for final trials; disclose drift and do not make causal paired claims if conditions cannot be matched. One run per task is descriptive evidence, not statistical validation. Do not coach or repair baseline submissions.

### Dot assignment and project boundary

Craig initially clarified that Dot had worked on Lighthouse and Koios but had no Craig Architecture context yet. A Lighthouse Project record, a repository checkout, a working conversation and a delivery channel are separate concerns. The checked local Lighthouse Add Project code documents repository registration, not automatic Dot dispatch. At that point no Craig Architecture receiver was verified. Craig subsequently reported Dot's PR #21; its verified GitHub author and analysis-only output establish delivery of this assignment. No claim is made about automatic multi-project dispatch or runtime isolation.

Issue #5 is the durable assignment/reply surface and PR #21 now carries direct review feedback. Dot used the dedicated `dot/dace-07-consolidation-analysis` branch. The assignment requires a fresh project context/dedicated checkout; the exact execution context is not independently observed here. Do not reuse a Lighthouse/Koios working directory or conversational instructions. Identify repository, pinned inputs, task issue, permitted outputs, verification and PR target. Dot replied with a corrected head and Codex verified it in the same PR thread, establishing this bounded review/revision exchange; a comment alone would not prove receipt. No general automatic dispatch, runtime isolation, new credential/account permission or live Lighthouse registration is established by that exchange.

For the original DACE-07 assignment, Dot owned only a review-class consolidation analysis and supporting native evidence. It classified useful versus redundant repetition and mapped potential edits to later owners. That assignment did not confer later content ownership, corrective scope or merge authority.

### Verified delivery and authority checkpoint — 2026-12-03

| PR | PR head | Merge to main | Bounded result |
| --- | --- | --- | --- |
| [#21](https://github.com/craigholland/craig_architecture/pull/21) | `dfa53ba0da7a4bc58bd193214f85f09c27442679` | `a802dd58a72a8ca229bb518a1309d36d1c7529d0` | DACE-07 analysis and corrected baseline hash provenance; no canonical edits. |
| [#22](https://github.com/craigholland/craig_architecture/pull/22) | `9ce6724752815ac14d3e81e9174f028290f1a812` | `504c5a799099bd6ff293ee232a60400f8faa47cd` | DACE-11A completed: 7/8 adequate; T04's critical failure remains historical evidence. |
| [#23](https://github.com/craigholland/craig_architecture/pull/23) | `f9660ed637bb13ca39e7bd2cc92d4c3e6d4dbeb6` | `48396254e3227881d7c26288a4b989d9fba35877` | C01 fixture corrections; no fresh trial result. |
| [#24](https://github.com/craigholland/craig_architecture/pull/24) | `77b3692fb40124abceb6a60b46be1c03f7c910e6` | `45d6d62436bac8ccf6292ed691302e7ff5cd6d19` | C02 native-template catalog validation. |
| [#25](https://github.com/craigholland/craig_architecture/pull/25) | `e5d93886780ade2beb22dc27ab25870ebaad70e4` | `50300dc4d08aa27d1b08e4e83603b6b456e19634` | C03 optional practice and standard binding prompts. |

Craig accepted retaining the frozen baseline and the [proposed comparison targets](dace-comparison-addendum.md): 8/8 passes under the frozen rubric without regressing prior critical invariants or scores, and a median of the eight conservative paired documented-reading ratios at most 0.85. Missing supported bounds, including the damaged T07 trace, can leave that reading target unproven. Report fixture/tool corrections separately from guide-reading changes. Neither the original T04 result nor any raw trial was revised.

Craig [delegated DACE-only dispatch, technical review/revisions and exact-head merges of passing PRs to Codex](https://github.com/craigholland/craig_architecture/issues/2#issuecomment-7392054022). The merge authority ends when DACE is complete; architectural meaning, physical moves, release/version and deployment authority were not transferred. In-app dispatch and GitHub replies worked for these bounded tasks: see the [C02 claim](https://github.com/craigholland/craig_architecture/issues/9#issuecomment-7392368477), [C02 handoff](https://github.com/craigholland/craig_architecture/issues/9#issuecomment-7392419028) and [DACE-03 claim](https://github.com/craigholland/craig_architecture/issues/11#issuecomment-7392828426). This is not proof of automated dispatch or runtime isolation.

G3 reviews the effect of a change. Explanatory implementation within the approved G2 design proceeds on its bounded assignment without a new blanket approval. A new or changed normative meaning, applicability rule or requirement still needs its governing decision. Neither the root dispatch nor this record adopts the whole G3 packet. The subsequent approvals and implementation are recorded below.

### Integrated implementation status — 2026-12-03

PRs #26-30 deliver the approved root, canon, practices, governance and eight task routes at existing paths. #31 independently verified integration and froze the trial guide at `f4a75ba29d4c95b732707593c40e323d1f3237c4`. Preservation #33 and final evidence #32 merged later and do not move that pin. See [DACE-12](../Reviews/dace-12-integrated-assessment.md) for completed technical evidence, bounded architectural results, protocol/measurement limits and a recommendation. Craig [accepted G7](../Reviews/dace-g7-acceptance.md) on those limits. Independent review, passing exact-head merge and closure of #18 and #2 are the final administrative steps; the temporary DACE-only merge delegation then ends. There is no assigned collection version or release.

Craig [explicitly approved](https://github.com/craigholland/craig_architecture/issues/2#issuecomment-7393100823) the two exact [A/H01 and B/H13 additions](https://github.com/craigholland/craig_architecture/issues/2#issuecomment-7392917356). [A/H01](../Authoritative/Canon/Persistence/state-ownership-and-projections.md#state-recovery-limits-honestly), merged in PR #27, is a qualified rebuildability preference, with actual recovery limits and exceptions. [B/H13](../Authoritative/Canon/Supplements/Python/orm-and-migrations.md#selectable-generated-revision-origin-policy), merged in PR #28, is a selectable generator-origin policy for an explicitly bound migration scope, not a blanket mandate. The core, ontology and existing selected standards remain unchanged. The other recovered practices and their retained or excluded meanings are recorded in the [practice source map](../Reviews/dace-05-practice-source-map.md). The [independent P3 audit](https://github.com/craigholland/craig_architecture/issues/16#issuecomment-7393658576) reviewed the earlier merged subject `e7499b3f5af3d33b05888c67aff783cf6e2c6935`; this current-status correction does not change that review's subject.

## Sequencing

1. Record G2 in the master, active execution plan and GitHub parent/#4. Preserve the earlier registration and review subjects.
2. Freeze and execute DACE-11A against the original pin; keep failures visible. DACE-07 analysis and DACE-09 preservation can proceed independently on immutable inputs.
3. Review actual baseline results and applicable design/consolidation analysis. Present concrete Layer 1–4, practice descriptions and any corrective authorization requiring G3. Identify unresolved compatibility/meaning decisions explicitly.
4. Release later work only after its actual prerequisites and gates. Physical movement requires separate justification/approval. G3–G7, merge, release/version assignment and deployment are not bypassed.

## Risks And Unknowns

- The [additive recheck](../Reviews/dace-07-correction-recheck.md) retains PR #21's earlier provenance finding. Direct delivery and a passing review do not imply general autonomous dispatch, project isolation or ownership of dependent work.
- Trial model/backend pinning and OS isolation are limited by the exposed tools. Preserve those limits in comparisons rather than invent capabilities.
- Explain the distinction between independent practice use and formal core adoption without weakening applicable ontology or binding requirements.
- Static duplicate counts are upper bounds, not a deletion target or evidence of whole-task savings.

## Exit Criteria

DACE-02, DACE-07 and DACE-11A are complete; the original inputs and failed baseline T04 outcome remain preserved. DACE-09 preservation is complete in #33. The [final trials](../Reviews/dace-11b-final-trials.md) passed the architectural rubric in 8/8 tasks without regressing any prior passing score or adequate critical criterion; T04 criterion 5 is now adequate (2/2). T01 omitted the required opening listing and T03 failed strict temp confinement on its first install. Those are protocol deviations, not architecture failures. The median-of-eight reading target remains unproven. The [integrated assessment](../Reviews/dace-12-integrated-assessment.md) remains the pre-decision evidence. Craig [accepted that bounded result at G7](../Reviews/dace-g7-acceptance.md), including the baseline T07 and final T08 trace limits and the unproven 15% reading target.

## Related Artifacts

- [Umbrella #2](https://github.com/craigholland/craig_architecture/issues/2)
- [Baseline trials #7](https://github.com/craigholland/craig_architecture/issues/7)
- [Dot consolidation analysis #5](https://github.com/craigholland/craig_architecture/issues/5)
- [Continuous preservation #6](https://github.com/craigholland/craig_architecture/issues/6)
