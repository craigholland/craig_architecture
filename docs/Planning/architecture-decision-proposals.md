---
id: craig-architecture-state-guarantee-proposals
title: State Guarantee Decision Proposals
summary: Prepares explicit options for stronger recovery and publication guidance
  without adopting unseen requirements.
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
- state
- applicability
related:
- ../Authoritative/Identity/core-profile-obligations.md
- ../Authoritative/Identity/approval-and-deviation-policy.md
- ../Authoritative/Canon/Architecture/behavior-and-state.md
- ../Reviews/architecture-source-reconciliation.md
- buildout-status.md
- ../Authoritative/Canon/DomainModeling/README.md
- ../Reviews/domain-modeling-source-reconciliation.md
- ../../examples/domain-identity-and-history.md
- state-guarantee-candidates.md
- ../Reviews/persistence-source-reconciliation.md
- ../Authoritative/Canon/Persistence/README.md
- authority-guarantee-candidates.md
- ../Reviews/identity-authority-source-reconciliation.md
supersedes: []
---

# State Guarantee Decision Proposals

## Objective

Prepare the concrete decision surface for stronger state guarantees discovered during architecture reconciliation. The approved conditional core remains in force. These proposals are not adopted standards.

## Inputs

- [Core obligations](../Authoritative/Identity/core-profile-obligations.md): concerns require explicit semantics when present.
- [Approval policy](../Authoritative/Identity/approval-and-deviation-policy.md): new normative meaning needs review and the authorized decision.
- [Behavior and state](../Authoritative/Canon/Architecture/behavior-and-state.md): current explanation.
- [Source reconciliation](../Reviews/architecture-source-reconciliation.md) and [domain assessment](../Reviews/domain-modeling-source-reconciliation.md): maintainer evidence, outside adopter reading routes.

## Proposed Work

### P1 — Projection recovery applicability

The core currently requires identifying authoritative sources and refresh, reconciliation, or recovery expectations for derived representations. A stronger universal rule that every projection is fully rebuildable is not yet adopted.

Recommended direction for WP04: require the project to state its recovery class and limits, then supply a stronger opt-in recoverability profile where a full rebuild guarantee is promised. Describe prerequisites, retained inputs, policy/version dependencies, failure behavior, and a meaningful recovery check. An explicitly lossy or externally dependent representation must not be described as fully rebuildable.

Alternative: require universal full rebuildability. This would exclude or impose migration work on projects with intentionally lossy projections or unavailable external reconstruction inputs. Craig decides whether to adopt either stronger normative form after WP04 prepares the precise scope and verification language.

### P2 — State changes and outgoing communication

The core requires a declared state/message relationship and relevant failure/duplicate-effect handling when reliable publication matters. It does not mandate an outbox for every project.

Recommended direction for WP04: specify guarantees by concern, distinguishing an intended effect, durable intent, provider acceptance, and confirmed delivery. Projects choose mechanisms satisfying the guarantee; provide a durable-publication pattern where required. Address failures before commit, between commit and dispatch, after provider acceptance, and on retry.

Alternative: mandate one publication mechanism universally. That creates obligations for systems with no such reliability requirement and still would not by itself prove every end-to-end delivery guarantee. Craig decides any added normative requirement after the wording and evidence expectations are reviewable.

### P3 — Contextual authority and meaningful history

WP03/WP05 own portable model and authority semantics; WP04 owns persistence/consistency implications. Preserve distinctions between actor, capacity, evidence, decision, effective time, recorded time, correction, and produced output where they matter. Prepare domain-specific applicability and examples before requiring any particular representation or global revalidation policy.

The [domain guidance](../Authoritative/Canon/DomainModeling/README.md) now explains these distinctions under the approved conditional core. The [membership example](../../examples/domain-identity-and-history.md) supplies concrete effective-as-of/known-as-of cases; its two-time representation is an example choice.

For WP04/WP05, prepare two explicit alternatives before choosing stronger shared requirements:

| Question | Proportionate semantic choice | Stronger guarantee option and cost |
| --- | --- | --- |
| What must a consequential decision remain explainable from? | Preserve the evidence/reference/version the project says matters, with stated limits. | Require reproducible historical decision inputs wherever authority is consequential; needs retained inputs, rule versions, and real reconstruction checks. |
| What does a correction do to earlier decisions? | Declare whether to reconsider, leave intact, or route for review. | Require automatic revalidation for a defined class of decisions; needs revocation/side-effect policy and handling of unavailable evidence. |
| How fresh must authority be at action time? | Declare the operation's evidence, freshness, failure, and reuse policy. | Require current revalidation for a defined consequential operation class; needs a trusted observation boundary and explicit race/unavailability semantics. |

Recommendation remains applicability-first semantics, followed by opt-in or precisely triggered stronger guarantees where justified. A blanket immutable/bitemporal model, always-revalidate rule, or universal role-assignment hierarchy is not adopted. WP04/WP05 must supply precise wording, compatibility costs, and actual verification expectations before a decision. Optional model explanations are not a completed approval of an expanded normative WP03 bundle.

### P4 — Schema-change mechanism and authority

WP04 explains portable stored-meaning, compatibility, migration review, and recovery choices. A universal generator-only revision rule, common ORM base, or one registry shape is not adopted. WP11 owns stack-specific mechanisms and any proposed supplement prescriptions.

The [candidate decision set](state-guarantee-candidates.md) now supplies precise applicability, proposed wording, alternatives, compatibility costs, and evidence for G1 projection recovery, G2 recoverable publication, G3 selective historical evidence, and G4 schema evolution. P3 authority freshness/revocation/revalidation choices are prepared separately in the authority candidate set below. All candidates remain draft and unapproved; explanatory guides and example policies do not resolve these standards decisions.

### P3 authority candidates now prepared

The [authority candidate set](authority-guarantee-candidates.md) supplies A1 protected-operation outcomes, A2 evidence freshness/revocation boundaries, A3 delegation/privileged scope, and A4 accountable evidence. Each has proposed wording, applicability, alternatives, compatibility costs, and real-boundary evidence expectations. These complete the prepared decision surface for the WP05 portion of P3, not its adoption. The state G1-G4 candidates remain unchanged and unapproved.

## Sequencing

WP02 explanatory guidance can proceed under the approved core. WP03–WP05 develop these options and actual acceptance/evidence examples. Architectural review and Craig's scoped decision precede adoption of any stronger shared requirement. No current task must wait merely because it does not need the proposed guarantee.

## Risks And Unknowns

Universal prescriptions can either conceal missing guarantees or impose unnecessary machinery. A profile name, schema, or passing unit test alone cannot prove recoverability, isolation, or reliable external effects. Exact normative wording and profile/version implications are still to be prepared by the owning packages.

## Exit Criteria

Each proposed requirement has clear applicability, rationale, alternatives, compatibility impact, actual verification expectations, review, and an explicit scoped decision before becoming authoritative. Pending source portions remain visibly pending until then.

## Related Artifacts

- [Approved core](../Authoritative/Identity/core-profile-obligations.md)
- [Source reconciliation](../Reviews/architecture-source-reconciliation.md)
- [Work status](buildout-status.md)
- [Candidate decision set](state-guarantee-candidates.md)
- [Persistence assessment](../Reviews/persistence-source-reconciliation.md)
- [Authority candidates](authority-guarantee-candidates.md)
- [Authority assessment](../Reviews/identity-authority-source-reconciliation.md)
