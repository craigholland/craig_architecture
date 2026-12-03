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

- PR #19 was merged by Craig; freshly fetched main is `d3b35c5ae08ba291e064c56b957e67be12c685df`. Its tree matches the reviewed preparation/design head `517bd89c786be4d94d1d26f43a8dc0577176c797`.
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
| DACE-11A #7 | Eight attempts/lead assessment complete: 7/8 adequate, T04 critical failure. Evidence PR #22 awaits review/integration; #7 remains open for that boundary. No actor owns guide content. |
| DACE-09 #6 | Active throughout: Codex owns additive preservation records, not edits to audited documents. |
| DACE-07 #5 | Corrected analysis-only PR #21 at `dfa53ba0da7a4bc58bd193214f85f09c27442679` is technically approved after the provenance recheck. Owner-authorized merge/integration remains pending; no canonical content edits are assigned. |
| Subsequent content/correction/integration | Prepare scoped designs and material G3 choices. No content implementation or C01/C02/C03 correction is released by this record. |

The existing per-path workstream map remains the coordination baseline. Before a later content PR, its issue names the actual implementer and exact paths. DACE-03 owns the root introduction; DACE-08 owns docs task navigation; DACE-04 owns portable canon; DACE-05 owns practices/discovery; DACE-06 coordinates adopter governance; DACE-10 integrates mechanics. No overlapping authoritative edits or implied approval transfer.

### Baseline trial execution

All eight tasks run before substantive intervention. Each actor starts without chat history (`fork_turns=none`), receives only its task/capsule and reads the exported original consumer guide through a logging helper. The withheld rubric is frozen outside the capsules. Fixtures and prompts are separately hashed. Logical access restrictions are instructed and attested; there is no OS-enforced sandbox.

Record actual artifacts, tests, read traces/repeats, local fixture/contract costs, errors, omissions and criterion scores. The tokenizer is pinned `tiktoken 0.12.0`, `o200k_base`; normalized literal document reads are estimates of visible text, not provider usage. Backend model subversion and hidden token counters are not exposed. Use the same invocation policy for final trials; disclose drift and do not make causal paired claims if conditions cannot be matched. One run per task is descriptive evidence, not statistical validation. Do not coach or repair baseline submissions.

### Dot assignment and project boundary

Craig initially clarified that Dot had worked on Lighthouse and Koios but had no Craig Architecture context yet. A Lighthouse Project record, a repository checkout, a working conversation and a delivery channel are separate concerns. The checked local Lighthouse Add Project code documents repository registration, not automatic Dot dispatch. At that point no Craig Architecture receiver was verified. Craig subsequently reported Dot's PR #21; its verified GitHub author and analysis-only output establish delivery of this assignment. No claim is made about automatic multi-project dispatch or runtime isolation.

Issue #5 is the durable assignment/reply surface and PR #21 now carries direct review feedback. Dot used the dedicated `dot/dace-07-consolidation-analysis` branch. The assignment requires a fresh project context/dedicated checkout; the exact execution context is not independently observed here. Do not reuse a Lighthouse/Koios working directory or conversational instructions. Identify repository, pinned inputs, task issue, permitted outputs, verification and PR target. Dot replied with a corrected head and Codex verified it in the same PR thread, establishing this bounded review/revision exchange; a comment alone would not prove receipt. No general automatic dispatch, runtime isolation, new credential/account permission or live Lighthouse registration is established by that exchange.

Dot's permitted deliverable is a new review-class consolidation analysis and optional supporting native evidence. It may classify useful versus redundant repetition, recommend concise conventions and map proposed edits to existing owners. It may not edit canon, navigation, templates, profiles, tools, contracts or historical reviews, decide applicability, move files, fix C01–C03, merge or release. Codex reviews the analysis PR before content owners apply accepted recommendations under their gates.

## Sequencing

1. Record G2 in the master, active execution plan and GitHub parent/#4. Preserve the earlier registration and review subjects.
2. Freeze and execute DACE-11A against the original pin; keep failures visible. DACE-07 analysis and DACE-09 preservation can proceed independently on immutable inputs.
3. Review actual baseline results and applicable design/consolidation analysis. Present concrete Layer 1–4, practice descriptions and any corrective authorization requiring G3. Identify unresolved compatibility/meaning decisions explicitly.
4. Release later work only after its actual prerequisites and gates. Physical movement requires separate justification/approval. G3–G7, merge, release/version assignment and deployment are not bypassed.

## Risks And Unknowns

- Dot's corrected PR #21 is technically approved; Owner-authorized merge/integration remains pending. A PR and direct revision exchange establish this bounded contribution, not a general runtime/dispatch capability or automatic project isolation. The [additive recheck](../Reviews/dace-07-correction-recheck.md) preserves the earlier finding and current disposition.
- Trial model/backend pinning and OS isolation are limited by the exposed tools. Preserve those limits in comparisons rather than invent capabilities.
- Current blanket core/ontology reading language needs an explicit G3 treatment so independent adoption is clear without weakening formal adoption requirements.
- Static duplicate counts are upper bounds, not a deletion target or evidence of whole-task savings.

## Exit Criteria

G2 is accurately recorded; all eight fresh baseline attempts and their honest results are preserved in PR #22; prior evidence/source identities are unchanged; analysis ownership and Dot delivery/revision status are explicit. Root-only G3-A, bounded G3-D correction release and the explicit comparison-target agreement are ready for Craig's decisions. Practice/canon implementation retains its analysis, correction and source-design dependencies. This increment does not claim completion of DACE-09, DACE-07 or the initiative.

## Related Artifacts

- [Umbrella #2](https://github.com/craigholland/craig_architecture/issues/2)
- [Baseline trials #7](https://github.com/craigholland/craig_architecture/issues/7)
- [Dot consolidation analysis #5](https://github.com/craigholland/craig_architecture/issues/5)
- [Continuous preservation #6](https://github.com/craigholland/craig_architecture/issues/6)
