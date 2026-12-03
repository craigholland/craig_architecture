---
id: craig-architecture-persistence-storage-contracts
title: Storage Contracts and Persistence Boundaries
summary: Expresses load, save, mapping, commit, and failure semantics through inward-owned
  consumer capabilities.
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
- persistence
- state
- core-guidance
related:
- ../../Identity/core-profile-obligations.md
- README.md
- ../Architecture/boundaries-and-composition.md
- transactions-and-concurrency.md
supersedes: []
---

# Storage Contracts and Persistence Boundaries

## Purpose

Keep persistence replaceable without hiding the guarantees the application actually depends on.

## Scope

Use when domain/application reasoning consumes storage. The [core](../../Identity/core-profile-obligations.md) requires inward dependencies, explicit external capabilities, boundary translation, and meaningful consumers.

## Binding Decisions

### Define what the consumer needs

A storage port expresses an inward consumer's required capability. It can be a protocol, callable, module contract, or interface. A repository can expose aggregate-oriented operations; a query capability can return a purpose-built projection. Generic CRUD for every entity is unnecessary.

| Relevant contract question | Meaning to make explicit |
| --- | --- |
| Which identity or selection? | Identifier namespace, absence, as-of/version filters, ordering or pagination if relied on. |
| What is loaded? | Authoritative state, a snapshot, or a possibly stale projection; consistency/freshness assumptions. |
| What does save do? | Validate/compare/write, stage changes, or commit them; ownership of the transaction. |
| What guards competing changes? | Expected revision, constraint, lock, serialized operation, or an explicitly weaker promise. |
| Which failure occurred? | Domain rejection, conflict, known unavailable/no commit, or commit outcome unknown as the actual boundary can distinguish. |
| What happens on retry? | Operation identity, repeated request meaning, result lookup, and any duplicate-effect limits. |

Include only questions affecting behavior. A `save` name alone answers none of them. A flush that sends writes within a transaction need not mean commit; an object returned from a mapper need not mean persisted success.

For a shared transaction, application services own the logical boundary and infrastructure owns its resource/commit mechanics. Repositories participate without independent commits. The selected [transaction ownership standard](transactions-and-concurrency.md#transaction-ownership-and-resource-lifetime-standard) supplies explicit session binding, short read/external-I/O/fresh-mutation phases and failure semantics.

### Translate storage representations

Outer adapters implement and depend on inward-owned contracts. They translate persistent row identity, domain identity, units, enums, nulls, dates, relationships, versions, and storage failures deliberately. Rehydration restores owned state under a stated contract; it should not accidentally repeat creation commands or emit external effects.

A simple record can serve more than one purpose if it preserves ownership and dependency direction. Separate domain and storage representations when storage requirements would otherwise define domain reasoning. An ORM object with a session, lazy load, or change hook can conceal external influences; make those dependencies explicit at the boundary.

Persisted metadata can support provenance, but default fields and inheritance do not establish evidence preservation or temporal correctness. Identify what is meaningful rather than imposing one base with identifiers/timestamps/JSON on every stored concept.

### Compose outside the reasoning

Application coordination owns the use case's transaction/effect sequence through declared capabilities. The persistence implementation supplies its actual mechanism; outer composition selects and connects it. Avoid hidden engine/session/provider construction in model lookup paths relied on as pure reasoning. Migration tooling and metadata discovery have their own explicit setup boundary.

## Constraints

The adapter may need to depend on domain types for mapping; inward dependencies must remain free of the concrete store. A database flag, mock repository, or shared session does not prove atomicity across all participating owners and effects.

## Non-Goals

No mandatory unit-of-work class, repository per entity, ORM, engine lifecycle, or global model registry is prescribed.

## Related Artifacts

- [Persistence route](README.md)
- [Boundaries and composition](../Architecture/boundaries-and-composition.md)
- [Transactions and concurrency](transactions-and-concurrency.md)
