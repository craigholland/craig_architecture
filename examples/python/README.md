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
last_reviewed: '2026-12-03'
owners:
- craig-holland
tags:
- python
- worked-example
related:
- ../../docs/Authoritative/Canon/Supplements/Python/README.md
- ../../docs/Authoritative/Canon/Supplements/Python/orm-and-migrations.md
- ../../tools/README.md
- ../../docs/Authoritative/Canon/Supplements/Python/implementation-standard.md
- ../../docs/Authoritative/Canon/Persistence/record-identity-standard.md
- ../../docs/Authoritative/Canon/Persistence/transactions-and-concurrency.md
supersedes: []
---

# Runnable Python and ORM Fixture

## Purpose

Demonstrate actual Python boundaries, explicit composition, meaningful tests and a safely scoped migration command.

## Scope

A small request/note guide fixture. It explicitly selects the [Python implementation standard](../../docs/Authoritative/Canon/Supplements/Python/implementation-standard.md), [Record Identity Standard](../../docs/Authoritative/Canon/Persistence/record-identity-standard.md) for its two application tables, and [transaction ownership/lifetime rules](../../docs/Authoritative/Canon/Persistence/transactions-and-concurrency.md#transaction-ownership-and-resource-lifetime-standard) with joined SQLite scopes. These choices do not extend the approved shared core. Alembic's bookkeeping table is outside the application-record classification.

Tested on Windows with Python 3.14.2, SQLAlchemy 2.1.9 and Alembic 1.20.1. The package declares Python >=3.10; this run does not prove every declared version.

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

The existing installed namespace is `guide_fixture`; packaging and namespace are unchanged. All production/test imports are absolute. Production elements have proportional Google-style docstrings.

| Surface under `src/guide_fixture/` | Responsibility |
| --- | --- |
| `domain/requests.py` | Framework-independent Request, RequestNote and RequestStatus; validation and identity-preserving cancellation. |
| `domain/errors.py` | All application-defined exceptions, their failure conditions and unknown-outcome flag; no framework dependencies. |
| `contracts/` | Three narrow consuming-application Protocols: requests, notes and transactions, with behavior/results/failures/guarantees. |
| `application.py` | UUIDv4 creation and use-case sequencing through injected capabilities; cancellation and note replacement preserve identities. |
| `adapters.py`, `bootstrap.py` | Minimal in-memory implementation and actual explicit composition. Both request adapters reject a reference held by a different request UID; same-UID writes preserve identity. Memory storage promises no multi-repository atomicity. |
| `orm.py` | Import-safe metadata for request/note rows; native Python UUID mappings, independent `uid` PKs, separately unique business/FK references. Reference and note text map to `Text`, without the former ORM-only 80/200-character limits; native validation still owns shape and meaning. |
| `repositories.py` | Map native values through the explicitly supplied shared Session; scope/worker checks, failure translation (including invalid stored request state), flush without commits. |
| `transactions.py` | SQLite-specific adapter with explicit begin, outer commit/rollback/close, joined rollback-only failure state and read-only enforcement. |

The fixture tests cover allowed, rejected, repeated and failed operations, independent application UUIDv4 creation, separate relationship identity, unique natural/FK constraints, unchanged UUIDs on metadata replacement, and native persistence round trips. Bounded AST checks support review of domain/error/Protocol ownership, absolute imports and production docstring presence; they do not prove semantic ownership or documentation quality in arbitrary projects. A subprocess import check prevents engine/Session construction at import.

Actual single-process SQLite tests demonstrate shared commit/rollback, failure after staged writes, caught-inner rollback-only state, rejected nested mode changes, required explicit scopes, worker guards and released connections. Read-only scopes guard repositories and use SQLite `PRAGMA query_only` to reject direct UPDATE; the setting is reset before pool return. This is cooperative transaction enforcement, not a security boundary against arbitrary code disabling the setting or opening another connection.

The external-wait scenario releases its read resources, simulates an intervening change with a separately composed Session, then rejects a stale cancellation after fresh revalidation. It performs no real provider call. The lost-acknowledgement test actually commits and then injects an acknowledgement exception: the application receives an outcome-unknown failure while a fresh read finds committed data. A combined regression confirms that a secondary close failure cannot replace that result. Setup/reset or rollback faults discard the affected resource; a cleanup-only failure after an acknowledged commit reports that the commit succeeded. No cleanup result is proof of non-commit after a lost acknowledgement. There is no generic retry or recovery.

`migration_demo.py` creates only a new temporary tree/database, generates and inspects the two table operations, upgrades/checks schema, inserts independently identified request/note rows, renames a business-reference column and back while checking UUID/FK retention, then drops and recreates only that disposable schema. Engines are disposed and the temporary tree is removed. It accepts no target URL and touches no project migration history. Production immutable-identity enforcement against arbitrary SQL and broader migration correctness are not proved by this example.

### Proof limits

The generated initial revision originates from Alembic; the naming-retention demonstration uses explicit temporary operations. No generated-migration profile is selected for other projects. SQLAlchemy `Uuid(as_uuid=True)` retains Python UUID values while SQLite emulates physical UUID storage. No PostgreSQL/native SQL UUID, production concurrency, multi-process Session behavior, other dialect, provider atomicity, live deployment, multi-head history, rollback after real user data, static typing, or cross-platform guarantee is established. Only the tested naming round trip has data-retention evidence; arbitrary migrations require their own checks.

## Constraints

Run only the declared fixture commands in their stated scope. Local example success is author evidence, not independent review or a universal stack profile.

## Non-Goals

No ORM mandate, common persisted-object base, live database, credentials, hosted resources or deployed migration reset.

## Related Artifacts

- [Python guide](../../docs/Authoritative/Canon/Supplements/Python/README.md)
- [ORM guide](../../docs/Authoritative/Canon/Supplements/Python/orm-and-migrations.md)
- [Tool environment](../../tools/README.md)
