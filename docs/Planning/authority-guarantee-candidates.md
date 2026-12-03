---
id: craig-architecture-authority-guarantee-candidates
title: Contextual Authority Candidate Decisions
summary: Prepares scoped outcome, freshness, privilege, and accountable-evidence requirements
  for review without adopting them.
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
- authority
- candidate-requirements
- review-questions
related:
- ../Authoritative/Identity/core-profile-obligations.md
- ../Authoritative/Identity/approval-and-deviation-policy.md
- ../Authoritative/Canon/IdentityAndAuthority/README.md
- architecture-decision-proposals.md
- state-guarantee-candidates.md
- ../Reviews/identity-authority-source-reconciliation.md
- buildout-status.md
supersedes: []
---

# Contextual Authority Candidate Decisions

## Objective

Make the remaining P3 authority decision surface concrete while preserving approved-core meaning and ordinary compatible project choices. The wording below is proposed additional shared guidance, not an adopted profile or a grant of operational authority.

## Inputs

- [Core](../Authoritative/Identity/core-profile-obligations.md) and [approval policy](../Authoritative/Identity/approval-and-deviation-policy.md).
- [P3 proposal](architecture-decision-proposals.md), [state G3 candidate](state-guarantee-candidates.md), and [current authority explanations](../Authoritative/Canon/IdentityAndAuthority/README.md).
- [Read-access](../../examples/contextual-resource-access.md), [changing authority](../../examples/authority-change-during-work.md), and [revision approval](../../examples/delegated-revision-approval.md) cases.
- [Source assessment](../Reviews/identity-authority-source-reconciliation.md), maintainer evidence outside adopter routes.

## Proposed Work

### Initial shared-scope disposition

The [approved selection/version policy](../Authoritative/Identity/initial-profile-and-version-policy.md) leaves these stronger shared guarantees unselected for the initial core while retaining useful optional explanation and project choices. The proposed additional guarantees below are not adopted. A future shared profile needs its own concrete scope, evidence, compatibility and approval.


### A1 — Explicit outcomes for declared protected operations

**Recommended applicability:** an adopting project identifies the protected operations covered, then applies an explicit evidence/result/enforcement contract. Do not impose one Boolean controller or policy engine.

**Candidate wording:** For each declared protected operation, identify the principal/accepted acting context, operation, resource/tenant scope, policy owner/version, required evidence, relevant conditions, and enforcement point. Distinguish an established permission from denial and unresolved/error states. Missing, pending, stale, or unavailable required evidence must not silently become a grant. Any fallback allowing an operation must have an independently valid, explicit policy basis; demonstrate that the effect boundary enforces it.

**Rationale/alternatives:** this avoids an accidental true result from deferred checks, missing resources, or exception paths while preserving intentional public or bounded-reuse policies. Alternative A requires all unsuccessful checks to deny immediately for every operation. Alternative B retains current core explanation duties and optional examples without an added shared protected-operation contract.

**Compatibility cost:** Boolean APIs may need explicit error/result semantics or a wrapper enforcing the distinction. Projects may need to inspect alternate entry paths and rule-combination behavior. No universal provider outage response, role roster, or grant schema follows.

**Evidence:** allowed and denied target/capacity cases, missing resource/evidence, provider error, unsupported policy, conflicting rules, and batch/direct/admin entry paths. A simulated decision does not prove endpoint enforcement. Relevant independent security-oriented review remains required for adopting new normative wording.

### A2 — Bounded freshness and revocation claims

**Recommended applicability:** operations whose permission depends on changing evidence declare their actual decision/reuse/revocation boundary. A stronger current-at-effect claim applies only where explicitly promised and demonstrable.

**Candidate wording:** Define the evidence source, relevant times/versions, permitted reuse/invalidation, unavailable-input behavior, and consequences of expiry/revocation for accepted work, queued effects, retries, and historical decisions. An operation claiming current authority at a consequential effect must identify and demonstrate the enforcement boundary that makes that claim true. A last-moment recheck must not be described as atomic with an independent provider effect unless the contract actually provides that guarantee.

**Rationale/alternatives:** a declared bounded-age observation can be appropriate; an instantaneous global revocation promise can require capabilities the system lacks. Alternative A requires live revalidation before every action, even when it adds no valid atomic guarantee. Alternative B retains only the core declaration duty. Automatic reconsideration/voiding of past decisions is a separate policy choice, not an implied consequence of correction.

**Compatibility cost:** existing unconditional caches or resumed workflows may need narrower claims, additional versions/fences, explicit invalidation, or deferred outcomes. No fixed TTL or universal bitemporal model is selected. Provider availability, delayed revocation knowledge, and irreversible disclosure remain explicit limits.

**Evidence:** stale/future/expired/revoked facts, conflicting recorded/effective time, changes between check and commit/dispatch, restart and retry after revocation, and the stated provider race. Actual integration is needed for race and revocation guarantees. The queued-work prose case is not that proof.

### A3 — Bounded delegation and privileged paths

**Recommended applicability:** delegated, system, administrative, repair, and bypass paths in a project's declared consequential scope have explicit authority and attribution. Avoid one mandatory runtime identity hierarchy.

**Candidate wording:** Identify the delegating or governing authority, delegate/service principal, permitted operations/targets, constraints, duration or termination, relevant revocation/subdelegation policy, return/escalation, and accountable owner. Preserve initiator and executor distinctions when they matter. A privilege/bypass path must not gain authority merely from a role label, environment, missing actor, recursive call, or tool capability; its allowed behavior must have a stated governing basis and meaningful checks.

**Rationale/alternatives:** concise bounded assignments and references can preserve accountability without requiring a per-action approval or a RoleAssignment/ExecutionBinding framework. Alternative A mandates a common runtime schema and structured protocol hierarchy. Alternative B keeps only core bounded-authority requirements and optional examples. Already compatible standing authorization remains usable; adoption must not introduce redundant permission requests for covered routine actions.

**Compatibility cost:** implicit system fallback, broad service credentials, or undocumented overrides may need scoping, attribution, or narrower claims. The existence of a technical credential still does not grant standards approval or publication authority.

**Evidence:** mismatched acting-for context, widened target/subdelegation, revoked or ended assignment, nested/exception context restoration, test-only bypass boundaries, and privileged alternate paths. Host/provider controls are evaluated for their actual capabilities; none are configured by this proposal.

### A4 — Accountable evidence for a declared operation class

**Recommended applicability:** a project promising later explanation for a named class of consequential actions defines its evidence and action-outcome relationship. Coordinate with unadopted state G3; do not require durable raw logs for every request.

**Candidate wording:** Preserve the interpretable actor/acting-context, operation/target/revision, policy/evidence basis, decision time and result, and observed effect outcome needed for the stated explanation. Separate stable principal from transient execution identity and author checks from independent review/approval. State retention/access/correction and evidence-write failure behavior. Where action/evidence atomicity or reproducibility is claimed, demonstrate that boundary; otherwise disclose its limits.

**Rationale/alternatives:** compact evidence references can explain decisions without indiscriminate raw payload collection. Alternative A requires durable effect-linked evidence for every action. Alternative B retains only current core accountability/preservation requirements with optional aids. Standards revision-bound approval already follows the adopted approval policy; A4 does not replace or loosen it.

**Compatibility cost:** in-memory audit buffers, generic system labels, or mutable evidence pointers may not support stronger claims. Retention, redaction, and access policy need an explicit owner. A tamper-proof or full replay claim is not implied by a hash or event name.

**Evidence:** initiator/executor attribution, changed approved revision, decision/action mismatch, unknown effect outcomes, evidence-write failure, restart retrieval, and correction/deletion limits. Security/authority and persistence reviewers need the actual implementation boundary for a stronger guarantee.

## Sequencing

1. Perform architectural and relevant security-oriented review of applicability, wording, alternatives, and evidence. This author preparation does not count as independent review.
2. Craig or an explicitly bounded delegate selects adopt, revise, or retain as optional explanation for each candidate against an identifiable revision. Scope agreement, document activation, and GitHub publication do not adopt candidates.
3. If adopted, reconcile owning requirements/profile/version implications, guidance, bindings/deviation routes, source coverage, and evidence. Keep the additional shared requirements unselected until their decision. Final source authoring treatment may explicitly exclude or route those prescriptions without approval; later adoption reopens affected requirement/evidence work.
4. Continue independent agentic, repository, verification, and supplement work under the approved plan. Do not silently import a product role hierarchy or complete a provider policy by assumption.

## Risks And Unknowns

No candidate is adopted. Reviewer availability, profile/version implications, and the exact protected/consequential operation classes remain to be decided in the applicable standards/project scope. Broad guarantees can either create unnecessary burden or conceal impossible races. Explicit limits and small applicable records should make adherence reasonably easy while preserving authority meaning.

## Exit Criteria

Each proposed added requirement has a revision-bound disposition and relevant review before activation. The resulting owning requirements and source records agree. Runtime guarantees are demonstrated by the claiming implementation rather than inferred from these prose examples.

## Related Artifacts

- [Authority routes](../Authoritative/Canon/IdentityAndAuthority/README.md)
- [P3 register](architecture-decision-proposals.md)
- [State candidates](state-guarantee-candidates.md)
- [Author assessment](../Reviews/identity-authority-source-reconciliation.md)
- [Current work status](buildout-status.md)
