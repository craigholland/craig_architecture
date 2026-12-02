---
id: craig-architecture-initial-release-scope
title: Craig Architecture Initial Release Scope
summary: Defines the Owner-approved breadth of the initial documentation release separately from core-profile obligations and approval policy.
doc_class: authoritative
template_refs:
  metadata: base_metadata@1.0.0
  content: authoritative_content@1.0.0
status: active
created: 2026-12-02
last_reviewed: 2026-12-02
owners: [craig-holland]
tags: [release-scope, documentation, architecture, governance, adoption, independence]
related:
  - ../../../README.md
  - ./core-profile-obligations.md
  - ./approval-and-deviation-policy.md
  - ../../Planning/initial-release-buildout.md
  - ../Canon/Ontology/Documentation-Ontology.md
supersedes: []
---

# Craig Architecture Initial Release Scope

## Purpose

Record Craig Holland's explicit agreement to the recommended comprehensive first-release scope on 2026-12-02. This decision establishes coverage for authoring and review; it does not adopt every architectural prescription discussed within that coverage.

## Scope

The initial release encompasses architectural philosophy, domain modeling, AI-assisted development, and supporting engineering governance. It presents Craig Architecture as a complete, independent guide. Required definitions, decisions, rationale, procedures, and examples are supplied locally, in the guide's own terms.

## Binding Decisions

The first release is intended to cover all of the following areas:

| Area | Approved coverage |
| --- | --- |
| Architectural philosophy | Stable domain meaning, responsibility ownership, inward dependencies, canonical/derived state, determinism, Explore/Exploit, maintainability, and reviewable increments. |
| Clean Architecture, SOLID, and Hexagonal Architecture | Complementary responsibilities, consumer-owned ports/contracts, adapters, boundary translation, source dependencies versus runtime invocation, explicit composition, and dependency injection. |
| Language-agnostic domain modeling | Strategic/tactical DDD guidance, vocabulary, contexts and their relationships, entities, values, aggregates, invariants, services, repositories, factories, and events, with applicability criteria. |
| Identity, participation, history, and work modeling | Identity/provenance, participants/capacities, associations, historical characteristics, temporal semantics, specialization, work identity/data, and invariant-preserving transitions. |
| Component and integration architecture | Logical ownership, public/private boundaries, cross-component interactions, shared capabilities, integration boundaries, and distinction from deployment choices. |
| Persistence and consequential state changes | Domain/persistence separation, transactions, concurrency/integrity, metadata, migrations, read representations, recovery, and committed-state/outgoing-message relationships. |
| Identity, authority, and accountability | Authentication/domain identity, acting capacity, permissions, relationships, privilege, consequential-boundary checks, audit, and distinct implementation/review/merge/release authority. |
| Local `__ai__.md` governance | Discovery, scope, parent/child guidance, rules, public surfaces, cross-folder assumptions, reconciliation, known gaps, runnable verification, freshness, and review of contract changes. |
| Agentic development | Roles, accountable parents, bounded specialists, skills, modes, protocols, workflows, delegation, escalation, handoff, capacity, materialization, and drift. |
| Planning and delivery | Discovery, architecture assessment, task contracts, acceptance, dependency-aware sequencing, integration ownership, whole-task review, and review/handoff boundaries. |
| Verification and evidence | Architectural/behavioral verification, test scopes, independent QA, applicable visual/product checks, CI/QA evidence, exact-head freshness, skipped/blocked checks, and proof limits. |
| Repository and release management | Principals, operation/target authorization, provider supplements, branch/review mechanisms, audit identity, specification releases, compatibility, and upgrades. |
| Language and technology supplements | Existing Python and ORM/migration guidance, plus established frontend, TypeScript, and tool-specific guidance in appropriate supplements or skills, each with explicit coverage. |
| Documentation, navigation, and external adoption | Local ontology/templates, ownership/supersession, stable identifiers, reading routes, catalogs, pinned references, bindings, deviations, and upgrades. |

Maintain buildout coverage for every approved area. Authoring research and its disposition records remain separate from the guide. Published examples explain their domain and assumptions completely within this repository. Application-specific models and policy choices remain illustrative or project bindings unless a portable principle is separately adopted.

## Constraints

All documentation follows the adopted ontology and versioned metadata/content templates. Neighboring disciplines retain distinct responsibilities within the collection.

The guide's authority and completeness are local. Its explanations do not rely on comparisons with older versions, named source projects, or historical influences. All reader-facing requirements, necessary rationale, procedures, templates, and examples must be usable without another repository, publication, or authoring research record. This preserves the established ontology's meaning while supplying its complete definition here.

Craig's additional aim is that agents can understand the collection easily and comprehensively and reasonably easily adhere to it. The buildout plan operationalizes this aim through navigation, procedures, examples, actual checks, and observed adherence scenarios. This authoring aim does not weaken the core or make unexplored prescriptions authoritative.

Release readiness requires substantive, coherent guidance for included authoritative areas, appropriate application guidance, and consistent relationships between standards. Ontology, metadata, links, catalogs, and examples must be checked. Significant contradictions must be resolved before affected guidance becomes authoritative. Research and review evidence retain their own classes and safe-use boundaries.

Published coverage and consumer obligations are separate decisions. The [minimum core obligations](core-profile-obligations.md) and [approval/deviation policy](approval-and-deviation-policy.md) have been approved separately. Individual modeling, consistency, authorization, and delivery prescriptions still require the relevant review and adoption decisions.

## Non-Goals

This scope decision defines coverage rather than a shared runtime framework, uniform application model, or automatic adoption of discussion material. The detailed topology and execution are governed by the separately approved buildout plan. Core obligations and approval policy retain their own decision owners. Publication actions require their separately scoped authorization.

## Related Artifacts

- [Repository scope and documentation ontology](../../../README.md)
- [Approved core-profile obligations](core-profile-obligations.md)
- [Approved approval and deviation policy](approval-and-deviation-policy.md)
- [Approved buildout plan](../../Planning/initial-release-buildout.md)
- [Documentation ontology](../Canon/Ontology/Documentation-Ontology.md)
