---
id: craig-architecture-docs-planning-initial-release-decision-bundle
title: Initial Release Decision Bundle
summary: Consolidate concrete first-edition recommendations without promoting author
  judgment into reserved approval.
doc_class: planning
template_refs:
  metadata: base_metadata@1.0.0
  content: planning_content@1.0.0
status: archived
created: '2026-12-02'
last_reviewed: '2026-12-02'
owners:
- craig-holland
tags:
- initial-release
- readiness
related:
- adoption-and-versioning-candidates.md
- state-guarantee-candidates.md
- authority-guarantee-candidates.md
- agentic-guarantee-candidates.md
- assurance-and-stack-candidates.md
- wp13-execution.md
- ../Authoritative/Identity/initial-profile-and-version-policy.md
supersedes: []
---

# Initial Release Decision Bundle

## Objective

Resolve author recommendations and their impact for one coherent Owner review. Existing core and ontology remain unchanged until their eligible decision.

## Inputs

[Core owner](../Authoritative/Identity/core-profile-obligations.md), [approval owner](../Authoritative/Identity/approval-and-deviation-policy.md), [scope](../Authoritative/Identity/initial-release-scope.md), the current [core candidate](../../profiles/core.md), and AD/G/A/AG/V/R/S candidate records. Base source revision: `a15f1f923c28b2f1d4d67a4d78fa9633b66673b5`.

## Proposed Work

### Recorded disposition

Craig approved the explained recommendation on 2026-12-02. The [operative decision](../Authoritative/Identity/initial-profile-and-version-policy.md) activates the exact core mapping and version policy, retains 1.0.0 as the proposed unassigned label, and leaves the fourteen stronger shared guarantees unselected for the initial core. The proposal text below is retained as its reviewed planning record; it does not claim release shipment.


### Recommended first-edition scope

| Decision | Concrete recommendation | Compatibility, evidence and authority |
| --- | --- | --- |
| AD1 | Approve the existing exact U01–U10/C01–C07 core mapping and its lookup format. | Ten universal obligations plus seven applicability-based concerns; no new model, hierarchy, tool or mandatory machine record. The source decision still owns every statement. Owner approval is reserved; activation needs an explicit revision-bound record and reconciled tooling. |
| AD2 | Approve semantic major.minor.patch classification; retain `1.0.0` as the proposed first comprehensive label, assigned only in a separately authorized release task. | Major for changed meaning that invalidates previously conforming covered behavior, tightened applicability, removed supported obligation/interface, changed reserved approval, or incompatible ontology interpretation. Minor for explicitly opt-in additions preserving existing selected obligations. Patch for corrections preserving meaning. Inspect effect, not edit size. Native template/schema versions evolve independently. |
| AD3 | Keep the first core at its already approved minimum. Supply broad explanatory guidance and optional aids; do not activate the fourteen stronger G/A/AG/V/R/S candidates as shared first-edition guarantees. | These are narrower-profile proposals, not hidden prerequisites of the core. Existing approved requirements remain binding. Projects can choose stronger local contracts through their own governance; a shared guarantee/profile needs its own concrete scope, verification and eligible adoption. |

### Disposition recommendations for all stronger candidates

The author recommendation for each row is **retain useful explanation; leave the added shared normative guarantee unselected for the first edition**. This is a proposed scope disposition, not approval or a rejection of the underlying engineering practice.

| Candidate | Reason and retained portable meaning | Required work before a future shared guarantee |
| --- | --- | --- |
| G1 | Core already requires authoritative/derived ownership and honest recovery expectations; universal historical rebuild machinery is unnecessary. | Named reconstruction scope, retained inputs/rule versions and an actual recovery comparison. |
| G2 | Reliable-publication applicability requires declared effect semantics; a universal outbox or durable-intent promise would add infrastructure. | Failure/retention scope, stable intent, real restart/retry/duplicate-outcome evidence. |
| G3 | Consequential history requires explicit preservation/correction semantics; exact replay is an additional claim. | Named decision/evidence classes, versions/retention and before/after-correction demonstration. |
| G4 | Deliberate evolution and operation authority already govern migration work; a universal detailed migration contract adds requirements. | Supported starts/active versions, actual engine data/upgrade checks and execution/recovery boundaries. |
| A1 | Core requires bounded authority and understandable failures; no common policy engine or result schema follows. | Declared protected operations, effect-boundary enforcement and independent security review. |
| A2 | Evidence freshness and revocation must match actual promises; no global instantaneous-at-effect guarantee is implied. | Explicit reuse/revocation boundary and real integration/race evidence. |
| A3 | Core already distinguishes capability from authority and preserves bounded delegation. | Exact stronger privilege/delegation contract and demonstrated alternate-path enforcement. |
| A4 | Core accountability and approval evidence remain required; durable raw logging of every action is not. | Declared consequential class, interpretable basis/retention and actual action/evidence relationship. |
| AG1 | Concise inspectable task records can satisfy core; an exact universal machine schema would burden direct work. | Governed schema, persistence/resumption semantics, compatibility and negative validation. |
| AG2 | Generated/manual/mixed ownership and drift matter when chosen; no generator or manifest is mandatory for all projects. | Selected source/template/renderer contract, reproducible drift check and mixed-edit policy. |
| AG3 | Capacity and integration ownership matter for delegated work; no scheduler, lease or heartbeat framework is universal. | Selected coordination runtime, actual claim/availability/recovery semantics and operator ownership. |
| V1 | Meaningful checks, honest evidence and actual review independence remain core; exact CI/QA packets and gates are optional. | Complete governed schema/gate selection, subject/delta rules and actual semantic validation. |
| R1 | Operation/target/principal authority remains core; provider controls depend on actual host capabilities. | Supported provider/control scope, effective enforcement inspection and bypass gaps. |
| S1 | Technology choices can use tested supplements without mandatory global lint/package/ORM defaults. | Selected versions, required checks and generator/maintenance rules with actual scope. |

### Decision and source closure are separate

This pass completes source authoring treatment by identifying the portable uptake and explicitly accounting for source-specific or unselected prescriptions. A source record may be finally revised or excluded without its proposed stronger rule becoming approved. Retain original partial reading notes and decisions as history; record the final inspection and excluded remainder. Do not close a genuinely unread relevant portable topic as though it were covered.

Source disposition is an author assessment. Owner approval, reviewer findings, project conformance, runtime certification and release authorization remain distinct. `routed` source portions can identify the actual local proposal or project-specific exclusion; they do not mean that proposal is adopted.

### Authority for this pass

Craig explicitly requested work on pending decisions, final source reconciliation and WP13 independent review/trials. The root author may assign bounded reviewers and walkthrough agents for that task and integrate their findings. They have technical review authority only; no standards approval, production operation, source-project retrofit or publication authority is delegated. Scope agreement does not approve the unseen AD/G/A/AG/V/R/S prescriptions.

## Sequencing

Prepare this bundle; obtain substantive technical review; run the six isolated-context consumer scenarios and repair material findings; present the exact candidate and evidence for Craig's reserved decision. Compatible editorial fixes and source authoring reconciliation proceed under the current assignment.

## Risks And Unknowns

The scoped recommendation is approved as recorded above. The collection release number remains unassigned; actual integrated review/trial evidence and publication authority retain their own boundaries. Historical proposal wording is not an unresolved current approval request.

## Exit Criteria

Every candidate has a concrete recommendation, preserved requirements, future applicability/evidence conditions and a clear approval boundary. Review findings and source closure accompany the exact candidate; unresolved reserved decisions are visible rather than silently answered.

## Related Artifacts

- [Adoption/version candidates](adoption-and-versioning-candidates.md)
- [State candidates](state-guarantee-candidates.md)
- [Authority candidates](authority-guarantee-candidates.md)
- [Agentic candidates](agentic-guarantee-candidates.md)
- [Assurance/provider/stack candidates](assurance-and-stack-candidates.md)
- [WP13 execution](wp13-execution.md)
