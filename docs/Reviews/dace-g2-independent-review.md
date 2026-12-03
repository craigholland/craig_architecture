---
id: craig-architecture-dace-g2-independent-review
title: DACE G2 Independent Review
summary: Assess G2 preservation, the frozen baseline and scoped G3 readiness with actual measurement and authority limits.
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
- independent-review
- g2
- g3-readiness
related:
- ../Planning/dace-g2-execution.md
- ../Planning/dace-g3-decision-proposal.md
- ../Planning/dace-execution-plan.md
- ../Planning/dace-02-information-architecture.md
- dace-g2-preservation.md
- dace-assets/dace-11a-protocol.json
- dace-assets/dace-11a-fixtures.json
- dace-assets/dace-11a-observations.json
- dace-assets/dace-11a-t04-counterexample.json
supersedes: []
---

# DACE G2 Independent Review

## Context

This is a separate-context Codex technical review of the working G2 increment, assigned by the integration lead. The reviewer did not author its planning, protocol, trials or preservation evidence, and changed only this new review. No baseline actor was coached, no submission repaired, and no network, memory or other chat was consulted. Same-host role/context separation is not organizational independence, enforced filesystem isolation, architectural approval or production certification.

The inspected repository HEAD was `f86531e` (frozen protocol), above merged preparation main `d3b35c5ae08ba291e064c56b957e67be12c685df`; the unchanged original guide pin is `210a98b3eb50a3675b4005881c3825835dcdc905`. Review observations were taken during 2026-12-03 19:46–19:52 UTC. All eight capsules had `output/evidence.json` by the last observation. The retained observations then covered T01–T06; T07/T08 outputs and relevant evidence were inspected in their original capsules. Completion of an attempt is distinct from accepted scoring, complete evidence integration and successful quality outcomes. Later additions require their own explicit review disposition.

## Content

### Reviewed subject

Read the contributor/root/documentation contracts, approval policy, core/ontology and verification owners; the G2 execution/proposal/design/master changes; frozen protocol/preparation/fixture manifest; preservation checkpoint/audit implementation; retained T01/T03/T06 evidence and outputs; the subsequently available T02/T04/T05 artifacts; and T07/T08 final outputs and relevant command evidence. T04's failing cleanup path was inspected and independently reproduced. This was not an exhaustive rerun or criterion-by-criterion certification of all eight submissions.

| Subject | SHA-256 at inspection |
| --- | --- |
| Frozen protocol | `5062889df7c66e2e74e2863673917ea5f573462083278000c1c51101c71cc710` |
| Frozen fixture manifest | `d2d3a58b2f55ec4f98559b41158f28afe4502e34f5320ed5e6b34c971761c681` |
| G2 execution record | `d3b85a68d6f6a6585648aaa7c33f466b0da22b31b8573121849697bb5a8b29de` |
| G3 decision proposal | `a960b4840ec1766e76d0d2c0c0d722aad3c656bac5e8f440789555ee6d1ae582` |
| Execution plan | `d4c3d0af0c35dc2cf70d9bd1b1ec4e44ac9584364e4f11e431591f1738cd63da` |
| Information architecture design | `ad765d9034444e747794754663ba680dda6029e37eaa84103f72c038bfaa9bef` |

### Material findings and release conditions

**F01 — Block a T04 quality-success claim: cleanup masks the selected uncertain outcome.** In T04 `project/store_trial.py`, lines 346–360, a lost commit acknowledgement becomes `CommitOutcomeUnknown`, then unguarded `connection.close()` replaces it. The service therefore cannot return its promised `UNCERTAIN` result. The independently rerun [lead counterexample](dace-assets/dace-11a-t04-counterexample.json) used a new temporary SQLite database and observed top-level `OperationalError("injected close failure")` with both committed row counts `[1,1]`. This violates the selected outcome contract; it is not merely an untested production concern. T04 `output/answer.md`, lines 3 and 43–51, reports 17 green author tests and excludes close failures. Those checks and that disclosure remain useful evidence, but cannot establish preservation of the invariant.

The frozen protocol's T04 criterion index 4 (fifth criterion) expressly includes cleanup preserving the primary outcome. Record the counterexample, affected criterion and critical failure alongside the unchanged author submission. Do not substitute author `pass` for a lead quality score. If the frozen partial-credit arithmetic would permit a high total, still expose the violated critical invariant and do not describe the task as successful invariant preservation or use that total alone to support an efficiency claim. The original R02 finding also remains open ([preserved review](post-pass-a-independent-review.md), line 45). This blocks an inaccurate acceptance claim, not authorization to correct the fixture under G3-D; repairing the trial submission would invalidate the baseline.

**F02 — Before intervention, supply concrete comparison targets and state the actual uncontrolled resource policy.** The inspected frozen protocol has quality arithmetic and descriptive-comparison limits, but no concrete reading-efficiency target or explicit task time/context budget policy. The [execution plan](../Planning/dace-execution-plan.md), lines 81–83, and [master](../Planning/DACE-master-specification.md), lines 825–829, require recorded conditions and concrete baseline-informed targets before intervention. A separately dated addendum can establish prospective targets while retaining the original protocol and acknowledging the original omission. It must record the actual baseline condition: no imposed task quota, inherited invocation policy, and unexposed backend/context caps; retain the same exposed policy for final observational runs.

No inspected requirement demands a finite task quota, and a new bounded eight-task baseline is not automatically required before all G3 work. These observations can support a qualified descriptive comparison. They cannot retrospectively become a controlled causal or fixed-budget experiment. Such a stronger claim would require a new fresh baseline before intervention, matched final conditions and continuing backend qualifications. No measured improvement is established yet.

**F03 — Resolve the shared Adoption/README implementation owner before dispatch.** The inspected [G3 proposal](../Planning/dace-g3-decision-proposal.md), lines 47 and 59–75, places adoption routing in G3-A/DACE-06 and a practice table in G3-C. The [approved design](../Planning/dace-02-information-architecture.md), lines 81–84 and 130–136, assigns this bridge to DACE-05, while the historical native issue graph gives DACE-05/#13 DACE-07/#5 and C03/#10 dependencies. Workstream coordination is not a second file owner. Keep the root introduction independent, and either leave Adoption/README changes with DACE-05 and its dependencies or explicitly record a narrow ownership transfer and justified prerequisite treatment at a PR boundary. Do not release the entire practice bridge through the less-dependent governance route. The lead proposed making G3-A root-only and deferring this bridge to DACE-05; that would resolve the ambiguity once reflected in the actual proposal.

### Authority and applicability assessment

The proposed root wording distinguishes borrowing a useful practice from formal conformance, retains immutable revision/scope/owner/gaps and the unassigned release, and preserves selected-standard prerequisites. The Adoption wording explicitly retains ontology-before-binding, applicable contracts and existing obligations; an already-bound project cannot rename itself out of an obligation. No core or ontology weakening was found in that wording.

G3-B's independent local-contract paragraph is compatible with coherent parent coverage, actual source inspection, rule ownership, current facts and runnable checks. It does not require an entire architecture or per-folder contract. Its stated all-linked-owner review, C03 and DACE-07 dependencies are appropriate: implementation must reconcile LocalContracts/README, `local-contracts.md`, `adoption-and-automation.md` and the aid's existing scope, rather than leaving contradictory routes or silently deleting safeguards. "Use the project's adopted documentation conventions" does not waive existing core ontology obligations.

G3-C preserves the three independent descriptions as ordinary navigation, not ontology axes, metadata requirements or conformance profiles. Concrete task routes still need actual essential/conditional/deeper sets and owner review; approval of the table shape does not approve all future practice additions. G3-D retains fixture/tool/aid correction boundaries and actual authority owners. Its C01 field constraints must be assigned to their real domain/storage owner without changing a standard to excuse a failing test. C02's malformed-ID negative paths and no-write-on-failed-generation requirement, and C03's optional selection prompts, remain appropriately bounded.

### Preservation and Dot handoff

Independent read-only comparison found all 296 original working-byte hashes unchanged. The frozen protocol, fixture manifest and preparation script match their Git objects at `f86531e`; all eight capsules' original guide, task and reader hashes match the manifest. Retained artifacts listed in the inspected collection matched their hashes. The preservation checkpoint retains 100 pre-increment review artifacts, original draft and 395 source-ledger rows; existing history was not rewritten. Added trial/preparation files are not modifications of those earlier reviews. The observed tracked delta consists of the three current planning files; no substantive consumer or corrective implementation preceded these trials.

G2 execution lines 63–78 and plan line 103 correctly distinguish a prepared issue from a fresh Dot context, receipt and claim. No successful Dot delivery is established. This blocks Dot-dependent contribution/dispatch, while independent baseline, preservation and decision preparation may continue. The intended Dot implementation role in G3-D is conditional, not an active assignment or merge/publication grant.

### Measurement limits

The reader logs before emitting stdout. Attempted-token totals therefore include encoding failures or output that was not delivered; they are upper estimates of normalized source text, not provider usage. Confirmed-emission lower bounds must exclude failed emissions and retain successful retries separately. Hidden prompts/reasoning, complete elapsed work, provider tokens and backend subversions remain unavailable. One run per task supports descriptive observations, not statistical attribution.

T07's original `reads.jsonl` has nine valid events and a damaged sixth line (`kens": 1289, "text_bytes": 7113}`). Raw SHA-256 is `f6813de43a0c033df232a20807c5c5f27a8075948328362c0421747e9459f41d`. Its `output/evidence.json` command index 9 (zero-based) captures exit 0 and a complete untruncated Record Identity Standard read, absent from valid raw events. A derived reconstruction of this one event from captured command evidence and immutable guide text is supportable if marked reconstructed, with unknown timestamp/order and trace-completeness limits. Preserve raw bytes and parse failure; do not call the raw trace fully valid or exact cumulative consumption. Likewise, exclude T08's failed workflow emission from a confirmed lower bound and retain its successful retry. These are measurement qualifications, not permission to repair actors' evidence.

### Initial G3 readiness recommendation

| Subset | Recommendation | Owner and remaining prerequisite |
| --- | --- | --- |
| G3-A root introduction | **Defer release pending evidence integration/addendum; wording is technically ready.** | DACE-03; complete baseline scoring/retention and F02 before intervention, then Craig decides the exact root-only wording. It need not wait for Dot or C03. |
| G3-A Adoption/README wording | **Defer.** | Resolve F03; keep with DACE-05 after DACE-07/C03 and applicable owner review. DACE-06 may coordinate governance meaning without a competing edit. |
| G3-B local-contract route | **Defer.** | DACE-05; DACE-07, C03, complete baseline evidence and review/reconciliation of linked owner pages. The quoted direction has no identified semantic blocker. |
| G3-C descriptions/routes | **Defer concrete implementation.** | The description shape is already G2 direction. DACE-05 owns the practice bridge and its dependencies; DACE-08 routes also retain DACE-03 completion and exact content-owner review. A generic route-design boundary is not a concrete reviewed route set. |
| G3-D C01/C02/C03 | **Defer current release until all baseline evidence is integrated and reviewed; bounded scope is technically suitable for Craig.** | Record failures, including F01, without requiring every baseline task to pass. Obtain the explicit corrective release; establish a fresh Dot context/claim or another explicit implementer assignment before dispatch. Codex reviews PRs; merge/publication remain separate. |

### Local verification

All commands used the repository `.venv/Scripts/python.exe` with `-B` to avoid reviewer bytecode writes. The inspected evidence-writing wrappers were not run; preservation was checked independently in memory, and only the counterexample's inspected input code ran against a new disposable database.

| Check | Actual result |
| --- | --- |
| `tools/docs.py check` | Exit 0, 197 Markdown artifacts before adding this review. |
| `tools/docs.py sources` | Exit 0, excluded 11 / revised 379 / split 5. |
| `tools/check_examples.py` | Exit 0; illustrative schemas/consistency only. |
| `tools/adoption.py check` | Exit 0; local structure/integrity only. |
| `-m unittest discover -s tools -p "test_*.py"` | Exit 0, 71 tests. |
| `tools/docs.py catalog --check` | Exit 0 before adding this review. |
| Independent T04 disposable counterexample | Exit 0; reproduced the defect, not an application quality pass. |

After adding this review and the new addendum, `docs.py check` and `catalog --check` both passed again with 199 Markdown artifacts. No fixture repair, full fixture regression rerun, external receiver test, hosted CI, final comparative trial, rendered-product acceptance or production test was performed. Structural passes do not close R01–R06 or establish final DACE acceptance. A review-class addition changes no indexed authoritative metadata; no catalog generation is needed for this file.

### Follow-up disposition of the lead's revisions

At 19:53 UTC, reviewed the new [pre-intervention addendum](../Planning/dace-comparison-addendum.md), SHA-256 `4ae6edaad21cb3d80da8eca60da70377e49b9df65f1e1ae03ff150d9ede9b4b6`, and revised G3 proposal, SHA-256 `158e849e3ecb9f79e275a3ba5da445ec5438e737f884052d6b4a203ddad7965a`. All eight attempts are now collected. Independently verified all 100 retained artifact hashes, the eight original immutable-input sets, and T07's unchanged damaged raw log.

- **F01 is preserved, not closed by a repair:** addendum lines 37 and 52–55 explicitly retain T04's failure and require the fifth criterion to become adequate with the combined-failure counterexample. This prevents the author's green suite from being presented as adequate cleanup safety. The final lead scoring record must remain consistent with this treatment; no complete accepted eight-task score record was present at this follow-up.
- **F02's resource-policy issue is resolved as a qualification:** addendum lines 31 and 44–48 disclose the original omission, actual no-imposed-quota policy, unexposed caps, model/tool differences and limits on causal claims. This is an honest observational baseline. The proposed targets are explicitly later than baseline and require Craig's agreement before intervention (lines 74 and 82). No bounded rerun is mandatory for this limited use.
- **One narrow F02 target detail remains before intervention:** line 59's “15% lower median documented guide-reading tokens” does not choose unique versus cumulative tokens or expressly include/exclude listing in the primary statistic. Those measures can move differently. Define the primary statistic and conservative interval aggregation before agreement: for example, all-eight-task cumulative guide attempts including listing, with the supported final median upper bound no more than 0.85 times the supported baseline median lower bound. If trace completeness prevents a bound, leave the target unproven. Secondary unique/repeat/local-input diagnostics remain valuable. The existing prohibition on dropping T07 or manufacturing an aggregate is appropriate.
- **F03 is resolved:** revised proposal lines 47, 59 and 63 make G3-A root-only, retain Adoption/README with DACE-05 and explicitly wait for DACE-07/C03. This supplies one owner without a dependency bypass.
- **Derived measurement treatment is acceptable with the stated limits:** observations now record T07's parse error and reconstructed event separately; retained raw bytes are unchanged. Addendum lines 61 and 67 retain unknown timestamp/order/completeness and prohibit a precise T07 percentage. T08's failed workflow emission is excluded from the confirmed lower bound and the successful retry retained. This does not turn damaged evidence into an exact trace.

The following recommendations supersede the initial table for the revisions identified above. “Ready” means technically suitable to present to Craig for that scoped decision, not architectural approval, dispatch, merge or publication.

| G3 subset | Final recommendation | Conditions retained |
| --- | --- | --- |
| G3-A root-only introduction | **Ready for Craig's scoped wording decision.** | Agree the comparison addendum's exact primary statistic/targets before implementation; accompany the decision with final lead scoring/retention. Root owner is DACE-03. No Dot/C03 wait is needed for this decision. |
| G3-A deferred Adoption/README wording and G3-B | **Defer implementation/release.** | DACE-05 retains the bridge and local-contract work after DACE-07/C03 and linked-owner reconciliation. Quoted direction has no identified core/ontology blocker. |
| G3-C concrete descriptions/routes | **Defer detailed implementation/release.** | G2 already approved the description shape; actual rows/routes, DACE-05 dependencies and DACE-08's DACE-03 prerequisite remain. No wholesale practice-content approval follows. |
| G3-D bounded C01/C02/C03 | **Ready for Craig's scoped corrective-release decision.** | Preserve the complete scored baseline and F01 before intervention, agree applicable comparison targets, and establish an actual implementer assignment/claim before dispatch. Baseline failure is a reason for correction, not a requirement to rerun until green. |

### Final baseline scoring readback

At 19:55 UTC, inspected the newly available [baseline assessment](dace-11a-baseline-trials.md), SHA-256 `165daaf610568cf6a08de6d8fc03adceb7615c0ecde47ff7017ec10a1021e0fd`, and native scores, SHA-256 `460b6b76564b92a949f6b18838a3421dc8ab015843f1235bc9109074d9a4c57d`. They record seven passing tasks and T04 scores `[2,2,2,2,0]`, total 8 but `quality_pass: false`. This satisfies F01's reporting condition and the final recommendations' baseline-scoring condition; the implementation failure remains preserved. Lead checks also retain T04's 17 passing submitted tests separately from the failing counterexample. The score record discloses T07's demo was not rerun by the lead and treats T08 as a design, not an executed workflow.

One small factual wording correction remains in the baseline assessment's T08 results row: “real failed-check handoff example” should say “concrete illustrative failed-check handoff” or equivalent. The actor explicitly did not execute that example. The row's existing design-only qualification and native score limits are otherwise accurate. This does not require rerunning T08 or block the root/corrective scope decision; fix it before presenting the final packet. The remaining comparison condition is the F02 primary-statistic definition and Craig's target agreement before intervention.

## Notes Or Findings

Present the root-only introduction and bounded corrective scope to Craig with the qualified baseline and proposed comparison addendum. Before intervention, retain F01 in accepted scoring and settle the remaining F02 primary-statistic detail and the T08 example wording; F03 is resolved in the revised proposal. Broader practice consolidation, historical-source recovery, H01's stronger default, H09–H14 additions, final efficiency acceptance and Dot-dependent execution remain explicitly deferred. This review supplies technical evidence within its inspected subject; Craig retains architectural decisions and later release authority.

## Related Artifacts

- [G2 execution](../Planning/dace-g2-execution.md)
- [G3 decision proposal](../Planning/dace-g3-decision-proposal.md)
- [Comparison addendum](../Planning/dace-comparison-addendum.md)
- [Approved organization and ownership](../Planning/dace-02-information-architecture.md)
- [Preservation checkpoint](dace-g2-preservation.md)
- [Frozen protocol](dace-assets/dace-11a-protocol.json)
- [Collected observations](dace-assets/dace-11a-observations.json)
- [Baseline assessment](dace-11a-baseline-trials.md)
- [T04 counterexample](dace-assets/dace-11a-t04-counterexample.json)
- [Preserved corrective findings](post-pass-a-independent-review.md)


### Follow-up Disposition — 2026-12-03 19:59 UTC

This narrow follow-up appends to the unpublished review whose prior SHA-256 was `f78190bd68ab482b4023f3782cf1dfb28ef1c6c3d578ea0819d6cb46e1ae2e8f`. All earlier inspection subjects, findings and time-specific statements above remain unchanged. Only the final comparison definition and T08 assessment wording were rechecked locally; no network or PR access occurred.

| Inspected current subject | SHA-256 |
| --- | --- |
| Comparison addendum | `24d37e9798b55f8148ce8737a9ab8e13ad2a61f1f6db4e3de04f02cdf3e1d123` |
| Baseline assessment | `99f6cd894827c54b38e330d5734f77075cdc7ccef1ac842fbf752a234f5779f4` |
| G3 proposal, unchanged from prior follow-up | `158e849e3ecb9f79e275a3ba5da445ec5438e737f884052d6b4a203ddad7965a` |

**F02's primary-statistic ambiguity is resolved.** Addendum line 59 now defines the median of all eight paired final/baseline cumulative documented-reading ratios, including listing/navigation output. Each ratio uses a supported final upper estimate divided by a supported baseline lower estimate, with a target no greater than 0.85. Unique-file counts are secondary diagnostics; no failed task may be omitted. If any of the eight lacks a supported bound, the aggregate is unproven. This is a concrete, conservative prospective decision target. It selects the median of paired ratios, rather than the ratio-of-medians illustration in the earlier review; that explicit selection is acceptable. Lines 61 and 67 continue to qualify T07 and forbid manufacturing a precise percentage from its damaged trace. The target is ready for Craig's agreement, not already agreed or achieved. No additional bounded baseline is mandatory for the stated observational use; the stronger-claim conditions remain as previously reviewed.

**The T08 wording issue is resolved.** Baseline assessment line 58 now says “concrete illustrative failed-check handoff” and expressly states design only, with no workflow executed. This matches the actor's actual evidence. F01's failed cleanup outcome and seven-of-eight baseline result remain intact; neither fix repairs or relabels the original trial submissions.

**Reported Dot state has advanced beyond the historical inspection.** The lead reports that the user identified Dot PR #21, that the lead fetched exact head `058041ed2c307c960e6f69c6ae4bedb99861073e`, and that independent lead review of that head is in progress. This follow-up did not inspect the PR or verify external state. Earlier pending-receipt wording is correct for its recorded subject/time; the lead will reconcile current planning separately. Reported availability of a contribution does not establish its acceptance, completion of DACE-07 or satisfaction of later content prerequisites.

| Decision/work | Current technical recommendation |
| --- | --- |
| Root-only G3-A | **Ready for Craig's scoped wording decision.** DACE-03 remains the root owner; baseline scoring/retention and identified wording issues are addressed. Implement only after the applicable decision and comparison-target agreement. |
| G3-D C01/C02/C03 | **Ready for Craig's bounded corrective-release decision.** Preserve the failed baseline and correction-versus-guide distinction; assign the actual implementer/scope before dispatch. This is not merge or publication approval. |
| Comparison addendum | **Ready for Craig's explicit agreement before intervention.** The primary statistic and conservative bound rule are now specified. Targets remain prospective and may ultimately be unproven. |
| Deferred Adoption/README wording, G3-B and concrete G3-C practice work | **Defer implementation/release.** DACE-05 retains ownership; DACE-07 contribution acceptance, C03 and linked-owner reconciliation remain prerequisites. DACE-08's actual routes retain DACE-03 and content-owner prerequisites. The reported PR alone closes none of them. |

No new material concern was found in this narrow delta. Same-host independent review, incomplete telemetry and observational-comparison limits remain unchanged. Earlier repository checks retain their exact subjects; this follow-up changes only this review artifact.
