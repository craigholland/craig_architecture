---
id: craig-architecture-examples-python-readme
title: Runnable Python and ORM Fixture
summary: Provides a small installed-package example and an isolated generated-migration
  demonstration.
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
- python
- worked-example
related:
- ../../docs/Authoritative/Canon/Supplements/Python/README.md
- ../../docs/Authoritative/Canon/Supplements/Python/orm-and-migrations.md
- ../../tools/README.md
supersedes: []
---

# Runnable Python and ORM Fixture

## Purpose

Demonstrate actual Python boundaries, explicit composition, meaningful tests and a safely scoped migration command.

## Scope

A guide fixture, not the fictional full reservation application or a production implementation. Tested here with Python 3.14.2, SQLAlchemy 2.1.9 and Alembic 1.20.1. The package declares Python >=3.10; this run does not prove every declared version.

## Binding Decisions

### Setup and tested commands

From the repository root, use the isolated Python environment described in the tool instructions. Substitute its Python executable for `python` (Windows: `.venv/Scripts/python.exe`). Install this optional local fixture with its pinned ORM extra:

```text
python -m pip install -e "examples/python[orm]"
python -m unittest discover -s examples/python/tests -p "test_*.py"
python examples/python/migration_demo.py
```

These commands were exercised in this fixture environment. The editable install is explicit package discovery, not ad hoc PYTHONPATH wiring. Generated egg metadata/caches are ignored. ORM dependencies are an example extra, separate from general documentation tooling.

### Owned surfaces and claims

`src/guide_fixture/domain.py` owns a small validated request state transition. `ports.py` declares its consuming store capability as a Protocol. `application.py` loads/cancels/saves through that port. `adapters.py` supplies an in-memory implementation without inheriting the Protocol. `bootstrap.py` assembles them. The thin package export imports only the pure domain value. These names and the state shape are examples rather than a common model hierarchy.

The tests cover invalid construction, collected-state rejection without writes, one write across repeated cancellation, adapter failure without reported success, actual bootstrap and metadata import without engine creation. There is no actor authorization, UI, concurrent transaction, broker or production storage guarantee in this narrow fixture.

`orm.py` declares one Base/metadata and one table without opening a database. `migration_demo.py` creates a new temporary tree/database, uses Alembic to generate the revision, inspects the generated table operation, upgrades, checks metadata drift, downgrades, re-upgrades and inspects actual schema state. The script disposes engines and cleans up its own temporary tree. It accepts no target database URL and touches no project migration history.

### Proof limits

The migration revision itself originates from Alembic. The fixture supplies its migration environment, and generation/review are separate from execution. Temporary SQLite schema success does not establish production dialect, data migration, deployment, backward compatibility, multi-head history, rollback after user data, static type checking or platform coverage. The miniature application raises its declared local errors; real adapters and interfaces need their own translation and evidence.

## Constraints

Run only the declared fixture commands in their stated scope. Local example success is author evidence, not independent review or a universal stack profile.

## Non-Goals

No ORM mandate, common persisted-object base, live database, credentials, hosted resources or deployed migration reset.

## Related Artifacts

- [Python guide](../../docs/Authoritative/Canon/Supplements/Python/README.md)
- [ORM guide](../../docs/Authoritative/Canon/Supplements/Python/orm-and-migrations.md)
- [Tool environment](../../tools/README.md)
