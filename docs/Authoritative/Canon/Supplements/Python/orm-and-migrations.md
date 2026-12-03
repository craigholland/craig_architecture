---
id: craig-architecture-docs-authoritative-canon-supplements-python-orm-and-migrations
title: SQLAlchemy Metadata and Alembic Migrations
summary: Explains a selected ORM stack with explicit metadata, import-safe registry
  and reviewed generated changes.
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
- supplements-python
- core-guidance
related:
- ../../Persistence/schema-evolution.md
- ../../../../../examples/python/README.md
- ../../Persistence/README.md
- ../../Persistence/record-identity-standard.md
- implementation-standard.md
supersedes: []
---

# SQLAlchemy Metadata and Alembic Migrations

## Purpose

Explains a selected ORM stack with explicit metadata, import-safe registry and reviewed generated changes.

## Scope

Practical explanation under the approved core and actual project assignment. Select mechanisms proportionately; additional profile or provider choices do not become universal obligations.

## Binding Decisions

This page applies when SQLAlchemy and Alembic are selected. Bind supported versions, database dialect, metadata/registry, session ownership and actual migration invocation. It does not prescribe an ORM or a single persisted-object base for every project.

Keep a coherent metadata surface for the migration scope and import the required model registry explicitly. A declarative base and deterministic constraint naming can make that scope predictable. Multiple metadata collections are an explicit design choice, not permission for accidental duplicate table owners. Shared row IDs/timestamps/provenance belong only where requirements justify them; domain identity can differ from row identity.

Model/registry import should declare mappings without creating an engine/session, HTTP app or provider client. Create connections in the active command/composition path. The migration environment resolves the selected database and supplies the intended `target_metadata`; avoid importing full application startup merely to discover tables.

### Transaction/session mapping for the selected ORM

Apply the [transaction ownership/lifetime standard](../../Persistence/transactions-and-concurrency.md#transaction-ownership-and-resource-lifetime-standard) when this mapping is selected. Services consume a narrow application-owned Protocol, not SQLAlchemy Session/Connection types. Outer composition injects a transaction adapter and repositories sharing the appropriate explicit Session/context. Infrastructure alone begins/commits/rolls back/closes; repositories can flush but cannot independently commit shared work. A Session is mutable and worker-confined, not shared among threads or concurrent tasks.

SQLAlchemy autobegin can start a transaction on reads as well as writes. Use explicit short scopes, or disable autobegin and require an explicit begin where the selected implementation supports it. Neither a Session object nor a query name proves that resources are released. End/close the preliminary read before provider/vault/network work; use a fresh mutation transaction and revalidate relevant state. Clear identity-map/lazy-load assumptions and return native values so a later detached access does not silently perform I/O. Fresh Session-per-phase versus reuse of a closed/reset Session is an explicit binding with tested transaction-state freshness, not a universal topology.

Declare nesting, read-only enforcement and failure behavior. Joined scopes retain rollback-only state after caught inner failures. A read-only flag alone is insufficient: test ORM/direct-statement enforcement and connection-setting cleanup on the selected engine. Ensure setup/commit/rollback/close failures release or invalidate resources as appropriate. A commit exception may be outcome-unknown even if cleanup later rolls back. Use stable identity and fresh-state reconciliation; do not silently retry the original effect or infer provider/store atomicity.

Integration evidence should exercise actual selected-engine multi-repository commit/rollback, nested caught failures, read-only behavior, pool/session release, external-I/O separation and relevant concurrent access. Mock-only sequencing cannot prove database atomicity or concurrency. The fixture uses actual temporary SQLite for its stated single-process boundaries; it does not establish PostgreSQL, production concurrency, other DBAPI behavior or distributed guarantees.

### Record identity mapping

When the [Record Identity Standard](../../Persistence/record-identity-standard.md) is selected, map `uid: UUID` and `<entity>_uid` UUID references without ORM/server generation defaults. Application behavior owns new UUIDv4 creation. An independently identified association/one-to-one record keeps its own uid and separately unique foreign key. Natural business references retain separate uniqueness. SQLAlchemy `Uuid(as_uuid=True)` preserves native Python UUID values and selects native storage where supported; the tested SQLite dialect emulates physical storage. Inspect actual dialect behavior rather than claim every engine has a native SQL UUID type.

### Metadata and migration review

Autogeneration compares selected metadata with the actual target schema and produces candidate operations. Review additions/drops, renamed concepts, type/nullability/constraints, data transformation, ordering, dialect behavior and upgrade/downgrade expectations. A generated file is not proof of intended business meaning; a rename can resemble destructive drop/add. Restrict the compared schema so unrelated tables do not become accidental deletion candidates.

### Selectable generated-revision-origin policy

A project may explicitly select the generated-revision-origin policy for a named migration scope and bind its approved generator, command and supported environments. Within that selected scope, create initial revision files, filenames and revision identifiers through that command; use metadata autogeneration for schema deltas where supported. Do not invent a revision file from scratch. Review the generated result against intended schema/data changes and supported prior states. Correct generated operations when needed for renames, data transformations, dialect behavior, ordering or downgrade behavior; a generator-created empty revision can carry reviewed custom operations. Record generation provenance and the actual checks. A departure from the selected origin rule follows the existing project deviation policy. Deleting or replacing deployed migration history requires separate explicit project authority.

Choosing Python, SQLAlchemy or Alembic alone does not select this policy. It does not require a shared ORM base, packaging tool or CI provider.

The [fixture](../../../../../examples/python/README.md) pins SQLAlchemy/Alembic, imports metadata without engine creation, and exercises shared transactions and independently identified request/note records. Its migration command generates/reviews an initial revision only in a new temporary SQLite tree, upgrades/checks/downgrades/re-upgrades, and exercises a naming round trip that preserves existing UUID values. It advertises only its tested command; production data migration, concurrent rollout, real credentials and other dialects remain outside its proof.

## Constraints

The approved core and applicable rule/operation owners govern. Evidence, role names, available tools and example formats do not grant approval or consequential operations. Use actual current project inputs and preserve existing compatible authorization.

## Non-Goals

No universal role roster, evidence format, runtime, provider, branch ladder, language framework, or automatic publication.

## Related Artifacts

- [Persistence owner](../../Persistence/schema-evolution.md)
- [Fixture](../../../../../examples/python/README.md)
- [State guarantees](../../Persistence/README.md)
