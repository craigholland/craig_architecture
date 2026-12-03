---
id: craig-architecture-domain-behavior-and-construction
title: Domain Behavior, Construction, and Storage Contracts
summary: Places rules, coordination, factories, repositories, and translation according
  to their consumers and invariants.
doc_class: authoritative
template_refs:
  metadata: base_metadata@1.0.0
  content: authoritative_content@1.0.0
status: active
created: '2026-12-02'
last_reviewed: '2026-12-03'
owners:
- craig-holland
tags:
- domain-modeling
- core-guidance
related:
- ../../Identity/core-profile-obligations.md
- README.md
- identity-and-values.md
- invariants-and-aggregates.md
- semantic-type-ownership.md
supersedes: []
---

# Domain Behavior, Construction, and Storage Contracts

## Purpose

Keep important domain reasoning understandable while allowing delivery, storage, and implementation choices to evolve.

## Scope

Use when deciding where behavior belongs or how models are created, loaded, and coordinated. The [core](../../Identity/core-profile-obligations.md) owns inward dependency direction, explicit external capabilities, understandable behavior, and deliberate evolution.

## Binding Decisions

### Place behavior with its meaning

| Responsibility | Meaning and suitable placement | Common misapplication |
| --- | --- | --- |
| Entity or value behavior | A rule that naturally belongs to that concept. | A mutable data container with duplicated rules in every caller. |
| Domain service | Domain reasoning spanning concepts without a natural single owner. Can be a function or module. | Moving all rules into a service merely to use the label. |
| Application service/use case | Coordinate input translation, authority inputs, loading, domain decisions, persistence, and effects. | Embedding transport, database, and domain policy in one unbounded procedure. |
| Factory | Construct a valid concept when meaningful creation rules or variants warrant a dedicated seam. | A registry or class hierarchy for trivial construction with no real variation. |
| Repository/store capability | Supply the load/save/query semantics an inward consumer actually needs. | Generic CRUD for every entity, with hidden transaction or delivery guarantees. |

An object method, pure function, or module can own the same domain rule. Rich behavior does not require object-oriented syntax. Avoid both rules scattered among adapters and a universal service that accumulates unrelated responsibilities.

### Semantic type ownership

Reusable native application types belong to their domain meaning even during exploration. Follow [semantic ownership](semantic-type-ownership.md) to distinguish service validation, storage/provider shapes and exclusively private execution state. Decorator syntax or the first service caller is not ownership.

### Construct meaningful valid states

Define required inputs, defaults with domain meaning, eligibility, and initial state. Expose time, randomness, generated identifiers, and observations through defined boundaries when they affect the outcome. A caller can supply them directly; an elaborate provider interface is unnecessary without a meaningful consumer.

Specialized construction can use explicit variant dispatch, composed builders, separate constructors, or factories. A shared factory is useful when the caller should not own that selection policy. Unknown variants and incomplete input need explicit results. Silent fallback to unvalidated generic data can conceal an unsupported concept.

Keep interactive, batch, and imported creation paths consistent with important invariants. Rehydration restores persisted state under a declared storage contract; it should not accidentally send notices or repeat creation side effects. Repairing invalid legacy data is a separate governed operation, not a constructor silently changing evidence.

### Specify the needed capability

An inward consumer defines storage semantics it needs: identities, selection/as-of meaning, absence, versions, conditional writes, commit ownership, and relevant failures. Outer adapters depend on and implement that contract, translating storage shapes. Composition selects the implementation. A port can be a callable or protocol; it need not be a formal interface class.

Separate read projections can serve different queries where useful. Their freshness and authoritative inputs need to be explicit when they affect decisions. A store should not conceal current-user lookup, event publication, or rules that belong to another owner behind a harmless-looking save method.

### Verify the consequential seam

Choose cases for valid and invalid construction, unsupported variants, external mapping, supplied time, rejected transitions, and load/save failures as applicable. Adapter checks need the actual integration behavior being promised. Avoid tests that only confirm that a factory calls another factory.

## Constraints

Provisional code can stay simple while preserving inward dependencies. Move stable reasoning as concepts become clear. Import-time globals, ORM base classes, naming conventions, and transport-generated types are not substitutes for explicit domain contracts.

## Non-Goals

No mandatory repository per entity, dependency container, universal factory, event-producing constructor, or functional/object-oriented style is required.

## Related Artifacts

- [Domain route](README.md)
- [Boundaries and composition](../Architecture/boundaries-and-composition.md)
- [Work example](../../../../examples/domain-work-lifecycle.md)
