---
id: craig-architecture-state-guarantee-candidates
title: State Guarantee Candidate Decisions
summary: Prepares precise applicability, proposed wording, alternatives, compatibility
  costs, and evidence before standards adoption.
doc_class: planning
template_refs:
  metadata: base_metadata@1.0.0
  content: planning_content@1.0.0
status: draft
created: '2026-12-02'
last_reviewed: '2026-12-02'
owners:
- craig-holland
tags:
- planning
- review-questions
- persistence
- candidate-requirements
related:
- ../Authoritative/Identity/core-profile-obligations.md
- ../Authoritative/Identity/approval-and-deviation-policy.md
- ../Authoritative/Canon/Persistence/README.md
- ../Reviews/persistence-source-reconciliation.md
- architecture-decision-proposals.md
- buildout-status.md
supersedes: []
---

# State Guarantee Candidate Decisions

## Objective

Make the WP04 decision surface concrete without adopting stronger requirements. The approved core and its explanatory guidance are already in force. Candidate wording below is proposed shared normative meaning; no profile or Owner approval is asserted.

## Inputs

- [Approved core](../Authoritative/Identity/core-profile-obligations.md) and [approval policy](../Authoritative/Identity/approval-and-deviation-policy.md).
- [Earlier proposal questions](architecture-decision-proposals.md).
- [Persistence explanations](../Authoritative/Canon/Persistence/README.md), [publication example](../../examples/state-change-and-publication.md), and [recovery/schema example](../../examples/state-recovery-and-schema-change.md).
- [Author reconciliation](../Reviews/persistence-source-reconciliation.md), outside adopter reading routes.

## Proposed Work

### Initial shared-scope disposition

The [approved selection/version policy](../Authoritative/Identity/initial-profile-and-version-policy.md) leaves these stronger shared guarantees unselected for the initial core while retaining useful optional explanation and project choices. The proposed additional guarantees below are not adopted. A future shared profile needs its own concrete scope, evidence, compatibility and approval.


### G1 — Bounded projection recovery, resolving P1

**Proposed direction:** keep core applicability-first; offer the following stronger guarantee only where a project explicitly promises full reconstruction of a named derived target. Do not require universal full rebuildability.

**Candidate wording:** A project claiming full reconstruction of a derived target must identify the target and recovery point, authoritative and supplementary inputs, required transformation/rule versions, retention boundary, and unavailable-input behavior. It must retain or otherwise guarantee availability of those inputs for the claimed scope and demonstrate a recovery comparison against expected domain meaning. A current refresh must not be described as exact historical reconstruction unless that stronger result is demonstrated.

**Rationale and alternatives:** This makes a stronger claim assessable while allowing intentionally lossy or externally dependent representations to state narrower expectations under core. Alternative A is a universal full-rebuild obligation, with migration/exclusion costs for missing inputs. Alternative B keeps only the existing core semantics with optional examples and adds no shared guarantee profile.

**Compatibility cost:** existing full-rebuild claims may need narrowing, version/input retention, or an actual recovery path. Projects making only current-refresh/reconciliation claims do not inherit historical retention machinery.

**Evidence:** loss/corruption of the derived target with retained authoritative input; reconstruction using declared versions; comparison of important facts and source revisions; unavailable-input failure. The worked example is reasoned, not executed proof. Any adopted guarantee needs a demonstrated implementation in the claiming project.

### G2 — Recoverable publication intent, resolving P2

**Proposed direction:** offer a bounded durable-intent guarantee when a project promises that a committed operation's outgoing obligation survives specified application failures. Do not mandate an outbox for every effect.

**Candidate wording:** For each operation claiming recoverable publication intent, the project must define the committed-state/intent boundary, supported failure and retention scope, stable intent identity, unresolved-work detection, retry/reconciliation behavior, and what milestone counts as completed. The implementation must prevent a committed obligation from becoming permanently undiscoverable within that scope. It must demonstrate failures before commit, after commit before dispatch, and after provider acceptance before acknowledgement. Duplicate/unknown recipient outcomes must be handled according to an explicit bounded effect contract; provider acceptance alone must not be claimed as recipient completion.

**Rationale and alternatives:** One-store state-plus-outbox is an available mechanism; equivalent verified recovery can also meet the promise. Alternative A mandates one mechanism, imposing unnecessary infrastructure and still leaving end-to-end effect gaps. Alternative B retains the current core declaration obligation and provides only optional mechanism guidance.

**Compatibility cost:** existing best-effort paths can remain explicitly best-effort under core. Existing stronger claims may need retained intent, receipts, duplicate handling, reconciliation, and monitoring. Guarantees depend on actual store/provider/worker availability and stated retention; permanent failure must not be hidden behind indefinite retry.

**Evidence:** actual store rollback and restart, unknown commit response, retained outstanding intent, repeated sends, recipient effect/receipt atomicity where promised, ordering/schema gaps, and unresolved permanent failure. Documentation or in-memory buffering alone is insufficient evidence.

### G3 — Selective preserved decision evidence, the WP04 portion of P3

**Proposed direction:** require precise preservation only for a project-declared class of consequential decisions that promises later explanation from the then-available evidence. Keep global authority freshness, revocation, and automatic revalidation with WP05.

**Candidate wording:** For each declared historical-explanation guarantee, preserve interpretable references or versions of the facts and rules needed to explain the stated decision at its effective and recorded/decision-time context. Define correction, supersession/retraction, retention, and unavailable-evidence behavior. Demonstrate the promised before/after-correction answers. If exact replay is not supported, state that limit and do not claim reproducibility.

**Rationale and alternatives:** selective evidence/version retention can satisfy this without a universal bitemporal database, immutable entity hierarchy, or replay of every operation. Alternative A requires full two-time reconstruction everywhere; this imposes unnecessary retention and transformation costs. Alternative B retains only the core preservation declaration plus optional examples.

**Compatibility cost:** stronger existing explanation claims may need stable evidence references, retained versions, and rule identity. Deletion/redaction, retention, and access policy must agree with the chosen claim. No correction automatically invalidates past decisions by this candidate.

**Evidence:** exact endpoint/future cases, earlier known-as-of versus current knowledge, later correction, missing/retracted evidence, and restart retrieval against the real store. Independent authority policy and freshness examples remain WP05 work; G3 does not resolve those questions prematurely.

### G4 — Bound schema evolution, adding P4

**Proposed direction:** a portable schema-change contract with a project-bound mechanism; stack supplements may add generator-specific rules. Do not universally require one base/registry or prohibit all manual revisions.

**Candidate wording:** A change to persisted structure or meaning must identify its owner, supported starting states, affected active readers/writers, authorized migration mechanism, reviewed operations, data transformation and invalid-input treatment, acceptance checks, execution authority, and recovery/irreversibility boundary. Generated operations must be reviewed for semantic intent; manual operations must follow the declared mechanism and review. Replacing migration history or removing supported data/upgrade paths requires explicit authority for that affected scope.

**Rationale and alternatives:** a generator can detect structure while missing semantic transformation or deployment intent. Alternative A makes autogeneration mandatory whenever a bound stack supports it, with a precise exception/correction process supplied by its supplement. Alternative B mandates generator-only revisions universally, excluding systems without the relevant metadata tools. Alternative C retains core evolution/authority requirements with optional guidance and no added shared contract.

**Compatibility cost:** projects may need to document supported upgrades and active versions, validate backfills, or state rollback limits. Tool/command specifics remain WP11. No migration execution or history reset is authorized by preparing or approving this standards wording alone.

**Evidence:** fresh initialization and supported upgrades where applicable; existing invalid data; constraints on the actual engine; mixed-version writes; interruption/resume; and the chosen rollback/roll-forward/restore procedure. The duration example provides review cases without a runnable migration.

## Sequencing

1. Review candidate applicability, wording, alternatives, compatibility costs, and verification adequacy.
2. Craig, or an explicit bounded delegate, selects adoption, revision, or retention as optional explanation for each candidate at an identifiable revision. Substantive independent review remains distinct from this author assessment.
3. If adopted, reconcile the owning authoritative requirement/profile, downstream implications, guidance, source disposition, and evidence routes. Until then, the additional shared requirements remain unselected. The final source authoring assessment can explicitly exclude or route their source prescriptions without approving them; later adoption reopens affected requirement/evidence work.
4. Continue independent WP05/WP11 and other approved work. This document does not supply those packages' unprepared policies or block unrelated core explanations.

## Risks And Unknowns

No candidate is adopted. Exact profile/version/distribution implications and independent reviewer capacity remain unresolved. A guarantee that cannot be demonstrated should be narrowed or left as a visible gap. The risk of universal machinery is unnecessary burden; the risk of vague claims is hidden failure. Shared requirements should make reasonable adherence observable without forcing the same implementation everywhere.

## Exit Criteria

Each candidate has a recorded, revision-bound disposition and relevant review before any new normative wording is activated. Pending source portions close only after their applicable decision and actual reconciliation. Approval of authoring or a GitHub push does not adopt these candidates.

## Related Artifacts

- [Proposal register](architecture-decision-proposals.md)
- [Persistence navigation](../Authoritative/Canon/Persistence/README.md)
- [Author reconciliation](../Reviews/persistence-source-reconciliation.md)
- [Work status](buildout-status.md)
