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
last_reviewed: '2026-12-02'
owners:
- craig-holland
tags:
- supplements-python
- core-guidance
related:
- ../../Persistence/schema-evolution.md
- ../../../../../examples/python/README.md
- ../../Persistence/README.md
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

Autogeneration compares selected metadata with the actual target schema and produces candidate operations. Review additions/drops, renamed concepts, type/nullability/constraints, data transformation, ordering, dialect behavior and upgrade/downgrade expectations. A generated file is not proof of intended business meaning; a rename can resemble destructive drop/add. Restrict the compared schema so unrelated tables do not become accidental deletion candidates.

When a project selects generated revision ownership, create revisions through its bound generator, retain provenance and review/correct operations for tool limitations. Hand-editing operations after generation and changing how revisions originate are different decisions. Blanket generated-only requirements and resets need their adopted policy/actual authority; do not delete deployed migration history as routine cleanup.

The [fixture](../../../../../examples/python/README.md) pins SQLAlchemy/Alembic, imports metadata without engine creation, generates an initial revision in a new temporary SQLite database, upgrades/checks/downgrades/re-upgrades it, and verifies schema state. It advertises only its tested command; production data migration, concurrent rollout, real credentials and other dialects remain outside its proof.

## Constraints

The approved core and applicable rule/operation owners govern. Evidence, role names, available tools and example formats do not grant approval or consequential operations. Use actual current project inputs and preserve existing compatible authorization.

## Non-Goals

No universal role roster, evidence format, runtime, provider, branch ladder, language framework, or automatic publication.

## Related Artifacts

- [Persistence owner](../../Persistence/schema-evolution.md)
- [Fixture](../../../../../examples/python/README.md)
- [State guarantees](../../Persistence/README.md)
