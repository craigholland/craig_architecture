---
id: craig-architecture-core-profile-obligations
title: Craig Architecture Core Profile Obligations
summary: Records the Owner-approved minimum obligations for the initial core profile and their conditional applicability.
doc_class: authoritative
template_refs:
  metadata: base_metadata@1.0.0
  content: authoritative_content@1.0.0
status: active
created: 2026-12-02
last_reviewed: 2026-12-02
owners: [craig-holland]
tags: [core-profile, adoption, architecture, local-contracts, verification]
related:
  - ../../../README.md
  - ./initial-release-scope.md
  - ./approval-and-deviation-policy.md
  - ../../studies/craig-architecture-research-findings.md
  - ../../studies/simba-architecture-study.md
supersedes: []
---

# Craig Architecture Core Profile Obligations

## Purpose

Record Craig Holland's explicit agreement on 2026-12-02 to the recommended minimum core obligations. This is a decision for authoring the initial profile; it does not assert that a published profile already exists or that reference projects have demonstrated conformance.

## Scope

The core establishes firm architectural and governance obligations that every adopter can demonstrate. Implementation detail remains proportionate to the project. Published collection coverage and minimum project obligations are separate decisions, as recorded in the [initial release scope](initial-release-scope.md).

## Binding Decisions

### Minimum obligations

| Obligation | Minimum expectation |
| --- | --- |
| Traceable adoption | Identify the specification version and immutable commit, project scope covered, accountable ownership, and project-specific bindings. |
| Documentation ontology | Follow the adopted ontology, metadata, and content templates. Distinguish binding requirements, plans, assessments, exploration, and release history. |
| Clear domain ownership | Define important concepts in project vocabulary. Identify owners of rules, authoritative state, and public contracts. Reuse or deliberately revise existing owners before introducing competing implementations. |
| Inward dependency direction | Inner reasoning remains independent of outer implementation details, including during exploration. Provisional responsibility placement preserves this invariant. |
| Explicit external capabilities | Express required external capabilities through inward-owned contracts, translate external representations at boundaries, and select implementations through explicit outer composition. Abstractions have meaningful consumers. |
| Understandable behavior | Make important invariants, allowed transitions, failures, and external influences explicit. Supply time, randomness, and external observations through defined boundaries when they affect domain outcomes. |
| Maintained local contracts | Cover owned source areas with discoverable `__ai__.md` contracts. Keep responsibilities, dependencies, public surfaces, cross-folder assumptions, known gaps, and verification current. A parent contract may cover a coherent subtree. |
| Explicit authority and bounded work | Identify who may make consequential decisions and perform operations. Work has understandable scope, acceptance criteria, and handoff expectations. Agent capability and passing checks do not grant authority. |
| Meaningful verification and review | Define runnable checks appropriate to affected behavior and boundaries. Before handoff, assess the assembled change, record what ran against which state, and identify failures, omissions, and remaining risks. Distinguish author verification from independent review. |
| Deliberate evolution | Keep exploratory structures easy to change. As concepts stabilize, clarify ownership, strengthen contracts/tests, and move stable reasoning to its intended home. Keep code and documentation cohesive and reviewable. |

These obligations concern observable behavior and working practice. An adopting project demonstrates them through its binding documents, local contracts, composition, implementation, and evidence.

### Conditional modeling obligations

When a concern exists in the adopted scope, its semantics must be addressed:

- Enduring identity: explain continuity as characteristics change.
- Roles and participation: distinguish the participant from its capacity when that distinction affects behavior or authority.
- Meaningful relationships: represent their attributes, constraints, or lifecycle when business behavior depends on them.
- Consequential history: define effective periods, replacement, correction, and preservation requirements.
- Coordinated state changes: identify consistency boundaries and required guarantees across related changes.
- Derived representations: identify authoritative sources and refresh, reconciliation, or recovery expectations.
- Reliable publication: define the relationship between committed state and outgoing communication, including relevant failure and duplicate-effect handling.

Required consideration of domain meaning does not prescribe one representation. A relationship may be an entity, record, or simple association according to its requirements. A small project may satisfy its explanation needs with a concise architecture binding and a few local contracts; a complex system needs proportionate detail.

### Additional profiles and project choices

The following remain with additional profiles or project bindings:

- language-specific tools and package conventions;
- particular ORM, database, broker, or framework choices;
- Party/Role or Activity class hierarchies;
- specific DDD tactical patterns whose applicability has not been established;
- detailed agent rosters, branch ladders, CI evidence formats, and hosted execution arrangements.

## Constraints

Core obligations must be explicit, inspectable, and partly enforceable while preserving evolutionary development. Existing projects may adopt incrementally through explicit scope and a migration record. Unmet core obligations remain visible as gaps; recording a deviation does not itself establish conformance.

The separately approved [approval/deviation policy](approval-and-deviation-policy.md) governs standards changes and downstream decisions. This core decision does not implicitly approve separate domain, consistency, authorization, or integration prescriptions beyond the obligations stated here. Its documentation and procedures support the repository's explicit aim of comprehensive agent understanding and reasonably easy adherence.

## Non-Goals

This decision does not require one language, package tree, model hierarchy, toolchain, agent roster, or universal runtime framework. It does not authorize publication, release tagging, retrofits of reference projects, or adoption of every topic in the broader collection by every consumer.

## Related Artifacts

- [Repository scope and ontology](../../../README.md)
- [Approved initial release scope](initial-release-scope.md)
- [Approved approval and deviation policy](approval-and-deviation-policy.md)
- [Historical findings and open questions](../../studies/craig-architecture-research-findings.md)
- [Simba modeling study](../../studies/simba-architecture-study.md)
