---
id: craig-architecture-docs-authoritative-canon-persistence-record-identity-standard
title: Record Identity Standard
summary: Preserve independently generated permanent UUIDv4 record identities within
  an explicitly selected persistence scope.
doc_class: authoritative
template_refs:
  metadata: base_metadata@1.0.0
  content: authoritative_content@1.0.0
status: active
created: '2026-12-03'
last_reviewed: '2026-12-03'
owners:
- craig-holland
tags:
- architecture
- applicability
- implementation-standard
related:
- README.md
- ../DomainModeling/identity-and-values.md
- schema-evolution.md
- ../Adoption/profiles-and-obligations.md
- ../../../../examples/python/README.md
supersedes: []
---

# Record Identity Standard

## Purpose

Preserve independently generated permanent UUIDv4 record identities within an explicitly selected persistence scope.

## Scope

A distinct selectable engineering standard, not an addition to the ten universal core obligations or seven conditional concerns. Select it explicitly by this document ID and immutable guide revision, naming the covered persistent application records and any migration/deviation boundaries. A catalog entry, use of a database or selection of Python alone does not activate it.

## Binding Decisions

### Technical requirements in the selected scope

1. Every persistent application record has its own independently generated, permanent UUID primary identity named `uid`.
2. Application behavior generates a UUID version 4 when creating a record. Generate it before mapping/persistence; persistence retains it rather than assigning or replacing it.
3. Foreign keys use `<entity>_uid` and the corresponding UUID type. A field referencing a request, for example, is `request_uid`.
4. Entities, associations and one-to-one relationship records each have their own independent primary uid. A unique relationship/foreign key does not eliminate the association record's uid.
5. Composite, auto-incrementing and natural primary keys are prohibited for these persistent application records. Natural business identities remain separately constrained for uniqueness.
6. External identifiers retain provider-defined semantic types and meaningful names. A numeric provider identifier is not mechanically renamed or converted into a record UUID.
7. Temporary observations, attempt/candidate IDs, correlation values and credential references do not automatically become persistent record identities. Classify by ownership and persistence meaning rather than renaming every `id` occurrence.
8. Ordinary updates, reconnection/repeated operations and relationship metadata replacement must not regenerate an existing record's UUID.
9. Migrations must preserve existing UUID values; do not call a new-identity generator merely because a column is renamed or representation changes.

These requirements are strict within the selected scope. A project may accept a scoped departure through its governance, but must not call that departure conformance to this standard. New creation and rehydration are different operations; restoring an existing record retains its identity rather than exercising the creation path again.

The scope is persistent application records, not a migration tool's own bookkeeping table. Bind that classification explicitly; an application association cannot be excluded merely by calling it infrastructure metadata.

### Distinguish three identities

Domain identity expresses continuity of an application concept. Persistent record identity uniquely and permanently identifies one stored application record. External identity belongs to another authority's namespace. They may be related without being interchangeable. One entity can have several independently identified relationship records and external aliases. A UUID by itself supplies no authentication or operation authority.

A request can have `uid: UUID` as primary identity and a separately unique business reference. Its one-to-one note has a different `uid` and unique `request_uid`; replacing note text preserves both. An external job number can remain a native integer under its meaningful name. A transient scan result need not acquire a persistent uid merely because it includes that number.

### Selection, non-selection and migration

Select this standard when the project wants this consistent record-identity contract across its stated persistence boundary, including relationship records. Record selection, record scope, application generation owner, native/storage representations, FK/natural/external identity mapping, actual verification and any existing gaps/deviations in the project binding/local contract.

If it is not selected, record that choice where persistent identity is being decided and explain the chosen identity ownership, generation, continuity, relationship and uniqueness semantics under the existing core concerns. No full catalogue of rejected optional standards is required. Core adoption can permit another justified identity scheme; it does not establish conformance to this separately selected standard.

For an existing non-UUID/composite scheme, prepare an explicit adoption/migration decision and reference mapping with affected callers, data/relationship checks and actual authority. Do not silently replace existing UUIDs, reset deployed migration history or claim compatibility from a mechanical rename. Schema evolution and execution authority retain their existing owners; no generator policy is added here.

### Represent and verify it in a selected stack

Language/storage representations are project bindings. Python uses native `UUID` values with application `uuid4()` creation. An ORM should map those values to the selected database's appropriate UUID representation, without a row/server identity default. The [fixture](../../../../examples/python/README.md) uses SQLAlchemy `Uuid(as_uuid=True)`: Python values remain UUIDs; the tested SQLite physical storage is an emulated representation, not a PostgreSQL/native SQL UUID proof.

Test independent UUIDv4 creation, native round-trip, one-to-one/association identity, unique natural/FK constraints, repeated operation and metadata replacement, and migration retention. Test rejection of prohibited key shapes in the actual selected schema. Full production concurrency, arbitrary migration safety and other dialect behavior require their own evidence.

## Constraints

The core/profile mapping, ontology and approved version policy remain unchanged. Scope exceptions must be explicit; technical requirements inside the selected scope must not be diluted into suggestions.

## Non-Goals

No universal selection, common persisted-object inheritance base, particular database/ORM/version, record identity for every transient value, generated-migration profile or authority to execute a project migration.

## Related Artifacts

- [README](README.md)
- [identity-and-values](../DomainModeling/identity-and-values.md)
- [schema-evolution](schema-evolution.md)
- [profiles-and-obligations](../Adoption/profiles-and-obligations.md)
- [README](../../../../examples/python/README.md)
