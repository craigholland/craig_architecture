---
id: craig-architecture-dace-issue-register
title: DACE Issue Register and G1 Authorization
summary: Record the actual umbrella, sixteen native children, verified blocker relationships and limited DACE-02 execution scope.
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
- issues
- execution-scope
related:
- DACE-master-specification.md
- dace-execution-plan.md
- dace-issue-register.json
- dace-02-information-architecture.md
- ../Reviews/dace-01-baseline.md
supersedes: []
---

# DACE Issue Register and G1 Authorization

## Objective

Connect the approved DACE issue structure to actual GitHub records and identify the work currently authorized. Craig approved the baseline and proposed issue structure on 2026-12-03 and explicitly instructed issue creation and beginning DACE-02; substantive restructuring stays behind the defined approval gates.

## Inputs

The approved G0 preparation is preserved in local commit `9a5ea9f68c693e7d2683c8a5ca22b4d3e8098b9d`, based on main `210a98b3eb50a3675b4005881c3825835dcdc905`. The native register records exact approved input hashes and actual issue IDs. Earlier reviews and check records retain their original G0 subjects. The [master](DACE-master-specification.md) and [execution plan](dace-execution-plan.md) now describe the limited G1 scope.

## Proposed Work

The [DACE umbrella #2](https://github.com/craigholland/craig_architecture/issues/2) contains a self-contained execution brief, baseline findings, input identities, gate boundaries and the child checklist. Each child contains objective, sources/targets, responsibility, dependencies, explicit non-goals, acceptance/checks and PR boundary. Repository preparation/design files remain local; issue publication does not publish the Git branch or a collection release.

| Workstream | Issue | Execution state at this registration | Native blockers |
| --- | --- | --- | --- |
| DACE-01 | [#3](https://github.com/craigholland/craig_architecture/issues/3) | accepted complete | None |
| DACE-02 | [#4](https://github.com/craigholland/craig_architecture/issues/4) | active design; G2 not approved | #3 |
| DACE-03 | [#11](https://github.com/craigholland/craig_architecture/issues/11) | gated backlog; not dispatched | #4, #7 |
| DACE-04 | [#12](https://github.com/craigholland/craig_architecture/issues/12) | gated backlog; not dispatched | #4, #5, #8, #7 |
| DACE-05 | [#13](https://github.com/craigholland/craig_architecture/issues/13) | gated backlog; not dispatched | #4, #5, #10, #7 |
| DACE-06 | [#14](https://github.com/craigholland/craig_architecture/issues/14) | gated backlog; not dispatched | #4, #7 |
| DACE-07 | [#5](https://github.com/craigholland/craig_architecture/issues/5) | gated backlog; not dispatched | #3 |
| DACE-08 | [#15](https://github.com/craigholland/craig_architecture/issues/15) | gated backlog; not dispatched | #4, #11 |
| DACE-09 | [#6](https://github.com/craigholland/craig_architecture/issues/6) | gated backlog; not dispatched | #3 |
| DACE-10 | [#16](https://github.com/craigholland/craig_architecture/issues/16) | gated backlog; not dispatched | #12, #13, #14, #15, #9 |
| DACE-11A | [#7](https://github.com/craigholland/craig_architecture/issues/7) | gated backlog; not dispatched | #3 |
| DACE-11B | [#17](https://github.com/craigholland/craig_architecture/issues/17) | gated backlog; not dispatched | #16 |
| DACE-12 | [#18](https://github.com/craigholland/craig_architecture/issues/18) | gated backlog; not dispatched | #17, #6 |
| DACE-C01 | [#8](https://github.com/craigholland/craig_architecture/issues/8) | gated backlog; not dispatched | #7 |
| DACE-C02 | [#9](https://github.com/craigholland/craig_architecture/issues/9) | gated backlog; not dispatched | #7 |
| DACE-C03 | [#10](https://github.com/craigholland/craig_architecture/issues/10) | gated backlog; not dispatched | #7 |

### Review annotations (proposed)

| Existing issues | Refinement for the assigned work |
| --- | --- |
| [#11](https://github.com/craigholland/craig_architecture/issues/11), [#15](https://github.com/craigholland/craig_architecture/issues/15) | In the philosophy-first introduction, show one annotated and explicitly optional application tree. Link to it from the task route; do not duplicate its explanation. Use a booking change to see whether a fresh reader can place the domain rule, service-owned storage contract and database implementation, identify a forbidden dependency, and choose a meaningful check. The example is not a required layout. |
| [#7](https://github.com/craigholland/craig_architecture/issues/7), [#17](https://github.com/craigholland/craig_architecture/issues/17) | Record the exact guide and project-fixture revisions for each trial. Hold the fixture revision fixed for any comparison that attributes results to documentation alone. Where a corrected fixture is needed, report that run as a combined documentation-and-fixture result rather than crediting the difference to the docs. |
| [#12](https://github.com/craigholland/craig_architecture/issues/12), [#13](https://github.com/craigholland/craig_architecture/issues/13) | At the [storage contract guidance](../Authoritative/Canon/Persistence/storage-contracts.md#define-what-the-consumer-needs), clarify whether the shared-transaction responsibility split is core, a recommended default, or part of the [explicitly selected transaction standard](../Authoritative/Canon/Persistence/transactions-and-concurrency.md#transaction-ownership-and-resource-lifetime-standard). Use the governing decision to resolve the ambiguity; this note does not choose an interpretation or change a requirement. |

**Tracker follow-up ([#2](https://github.com/craigholland/craig_architecture/issues/2), [#4](https://github.com/craigholland/craig_architecture/issues/4)):** [PR #19](https://github.com/craigholland/craig_architecture/pull/19) merged the preparation into `main` at `d3b35c5ae08ba291e064c56b957e67be12c685df`. Refresh the issue-body publication notes without rewriting the registration snapshot or treating the merge as a G2 decision. Keep the existing-path proposal in #4; any later physical move remains a separate compatibility decision.

These annotations record review suggestions only. They do not dispatch a workstream, change a dependency, or grant approval to implement or run trials.

## Sequencing

All 16 children are attached through GitHub's native sub-issue hierarchy. Each recorded hard dependency was added and read back; the graph is acyclic. DACE-01 is closed as completed because Craig accepted its baseline. DACE-02 is open/active for information-architecture comparison and a G2 proposal. All other children remain gated backlog, including corrective implementation and fresh agent trials. An empty or closed blocker list does not satisfy Owner approval gates or dispatch an engineer.

Codex owns DACE-02 design. Other candidate responsibilities remain proposals until actual dispatch. The information-architecture map assigns one implementation-owner workstream per baseline path, with reserved/frozen decision/evidence boundaries; it does not grant authority to change those files. No message or task was sent to Dot by this registration.

## Risks And Unknowns

Native blockers represent completion prerequisites, not all approval conditions. DACE-09 is continuous preservation work and does not block every content task on its eventual closure. Matched baseline trials precede intervention; DACE-02 may analyze unchanged inputs without running those trials. The full approved preparation is available in the local commit; the issues deliberately avoid links to nonexistent GitHub blobs for unpublished files.

## Exit Criteria

The umbrella and 16 native children exist, all hierarchy/blocker relationships are verified, DACE-01 acceptance is reflected, and DACE-02 has an explicit design-only assignment. G2 approval, substantive restructuring, corrective execution, independent trial dispatch, merge, release assignment and Git/collection publication remain outstanding permissions.

Native `dace-issue-registration-v1`, governed here, records approval scope, approved preparation identities, actual issue IDs/URLs/states, creation-body digests, dependency codes, verified API operations and limits. It is an execution record, not a new ontology axis or conformance profile. Later issue-state changes need their own observation rather than retroactive rewriting of earlier evidence.

## Related Artifacts

- [Umbrella #2](https://github.com/craigholland/craig_architecture/issues/2)
- [DACE-02 #4](https://github.com/craigholland/craig_architecture/issues/4)
- [Native register](dace-issue-register.json)
- [Information-architecture proposal](dace-02-information-architecture.md)
- [Accepted G0 baseline](../Reviews/dace-01-baseline.md)
