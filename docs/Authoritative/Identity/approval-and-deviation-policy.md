---
id: craig-architecture-approval-and-deviation-policy
title: Craig Architecture Approval and Deviation Policy
summary: Records the Owner-approved rules for standards changes, delegated maintenance, downstream deviations, and release authority.
doc_class: authoritative
template_refs:
  metadata: base_metadata@1.0.0
  content: authoritative_content@1.0.0
status: active
created: 2026-12-02
last_reviewed: 2026-12-02
owners: [craig-holland]
tags: [authority, approvals, deviations, governance, adoption, releases]
related:
  - ../../../README.md
  - ./initial-release-scope.md
  - ./core-profile-obligations.md
supersedes: []
---

# Craig Architecture Approval and Deviation Policy

## Purpose

Record Craig Holland's explicit agreement on 2026-12-02 to the recommended approval rules. Central ownership of shared architectural meaning, delegated routine maintenance, and local ownership of project choices govern the initial buildout and subsequent standards maintenance.

## Scope

This policy covers changes to shared standards, examples and explanatory material, project bindings and deviations, local `__ai__.md` contracts, and the distinction between content approval and publication authority. Craig retains final authority over Craig Architecture. Downstream project owners govern their implementations and bindings within the standards they adopt.

## Binding Decisions

### Shared standards changes

| Change | Approval boundary |
| --- | --- |
| Editorial maintenance preserving meaning | An authorized maintainer may complete spelling, link, formatting, and factual corrections through ordinary verification and review. |
| Examples and explanatory improvements preserving requirements | Maintainer approval with technical review appropriate to the material. A change in architectural meaning follows the normative-change path. |
| New or changed normative guidance, applicability, contracts, or required verification | Architectural review followed by Craig's approval, or approval by an explicitly delegated authority within its stated scope. |
| Core obligations, architectural invariants, ontology meaning, approval policy, or breaking changes | Approval is reserved to Craig initially. These changes affect adoption meaning or decision authority. |
| Publication, release tagging, or promotion | Follow separately granted release authority against the approved revision. Content approval alone does not authorize publication. |

Classify a change by its effect. A small Markdown edit can materially alter an obligation. Changing document class, activating binding content, altering supersession, or weakening verification may be a governance change rather than editorial maintenance.

Craig may approve a coherent reviewed bundle or establish durable delegation for a defined class of changes. Covered routine work does not require repeated individual requests. A delegation must identify its holder, scope, permitted actions, and limits; the existence of a maintainer role or available tool does not itself grant authority.

### Meaningful change and approval evidence

Meaningful standards changes require:

- the problem, proposed change, rationale, and affected standards;
- compatibility and downstream adoption impact;
- relevant validation and substantive review;
- explicit disposition of unresolved questions; and
- approval tied to an identifiable revision.

Keep author verification distinct from independent review. An independent AI reviewer may provide technical findings within its assignment; architectural approval comes from the authorized decision-maker. Material changes after approval require reassessment of affected review and approval. A scope agreement does not silently approve unresolved prescriptions. Questions must be resolved or explicitly delegated with a bounded decision scope.

### Downstream choices and deviations

| Situation | Required treatment |
| --- | --- |
| Permitted implementation choice | The project decides and records its binding where useful. Choosing an allowed representation or technology is ordinary application of the standard. |
| Stronger local constraint | The project may adopt it through its governance while preserving compatibility with adopted requirements. |
| Departure from an applicable requirement | Require an explicit project-owner decision, appropriate technical review, and a scoped deviation record. The upstream requirement remains unchanged. |
| Unmet core obligation | Record an adoption or migration gap. Local acceptance does not establish core conformance to that version. A change to the core requirement follows upstream review. |

Ordinary downstream deviations do not require Craig to act as liaison for every project. The project owner can accept a local departure and its consequences. Upstream involvement is required when the requested outcome changes a shared standard, establishes a generally supported exception, or interprets a requirement in a way that affects other adopters.

A deviation record identifies the exact version and requirement, affected scope, reason, alternatives and consequences, required safeguards or compensating measures, reviewer, decision-maker and decision, effect on conformance claims, and a review trigger, expiry, or exit condition where appropriate. Temporary deviations have bounded duration or exit conditions. Reconsider continuing deviations when the specification, implementation, or relevant assumptions change.

### Local contract changes

Updating exports or current implementation descriptions belongs in ordinary authorized delivery. Weakening an invariant, widening prohibited dependencies, or removing required checks requires approval appropriate to the rule's owner. A local contract cannot supply its own authority to relax inherited requirements. Reconcile affected sections as current contracts; do not use appended task history or metadata refresh as a substitute.

### Ontology and decision records

Use the adopted document ontology. Classify proposals and execution plans appropriately; assessments remain `reviews`; adopted decisions become `authoritative` within their scope; `releases` record what shipped. A deviation is recorded using the existing classes rather than introducing a new class. Lifecycle status alone does not create authority.

## Constraints

Approval, review, merge execution, and publication remain distinct permissions. Preserve authority boundaries through applicable project/provider controls where available. Validation is supporting evidence, not architectural adoption or permission to act beyond an assignment.

Current assignments: Craig is the standards Owner and reserved approver. Codex is the author/research custodian implementing the approved documentation buildout. This covers authoring, source reconciliation, scoped repository tooling/bindings, verification, and local commits. No general maintainer delegation, independent-reviewer appointment, or release/publishing authority is created by that assignment. Existing scoped authorization remains usable; later assignments must be explicit.

## Non-Goals

This policy does not assign project-specific branch ladders, role rosters, provider credentials, release operators, or operational permissions. It does not authorize publication or retrofits, waive core obligations, or change the meaning of the adopted ontology.

## Related Artifacts

- [Repository purpose and ontology](../../../README.md)
- [Approved initial release scope](initial-release-scope.md)
- [Approved core obligations](core-profile-obligations.md)
