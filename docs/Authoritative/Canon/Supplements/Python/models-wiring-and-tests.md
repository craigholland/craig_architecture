---
id: craig-architecture-docs-authoritative-canon-supplements-python-models-wiring-and-tests
title: Python Models, Wiring and Tests
summary: Explains model choice by responsibility, explicit dependencies, error translation
  and architectural test scope.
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
- README.md
- ../../../../../examples/python/README.md
- ../../Verification/scope-and-negative-paths.md
- implementation-standard.md
- ../../DomainModeling/semantic-type-ownership.md
supersedes: []
---

# Python Models, Wiring and Tests

## Purpose

Explains model choice by responsibility, explicit dependencies, error translation and architectural test scope.

## Scope

Practical explanation under the approved core and actual project assignment. Select mechanisms proportionately; additional profile or provider choices do not become universal obligations.

## Binding Decisions

Use domain-owned vocabulary and explicit validation for enduring rules. Dataclasses can reduce record boilerplate; frozen objects are not a complete deep-immutability or invariant proof. Plain objects/enums are useful when they express actual meaning. Transport/Pydantic validation models, ORM state and provider DTOs retain their respective boundaries; translate them into what core reasoning needs.

Reusable native application concepts belong to the domain from the outset, including during exploration. Only exclusively private execution state may remain with orchestration/implementation when it has no independent application meaning; this is not a decorator-based loophole. Apply the [selected Python standard](implementation-standard.md) for domain-owned application exceptions and consolidated application contracts. No Party/Role, Activity or persisted-object inheritance tree is required by the supplement.

Pass repositories, gateways, clocks and other external capabilities explicitly through constructors/parameters. Compose concrete implementations at CLI/app factories/worker bootstrap or test setup. A DI container can help repeated wiring or nontrivial lifetimes, but remains an outer detail. FastAPI request/dependency APIs, SQLAlchemy sessions, delivery task context and SDK failures should not become required core runtime objects.

| Test scope | Supply / inspect |
| --- | --- |
| Domain | Pure behavior, invalid construction/transitions, time/randomness inputs where relevant. |
| Orchestration | Explicit fakes implementing production contracts; call/effect order, retry and failure vocabulary. |
| Adapter | Mapping and real persistence/provider semantics for the selected environment. |
| Integration | Actual composition and contract compatibility; relevant installed-package imports. |

Runtime patching can help focused tests but is not the production dependency strategy. Difficulty substituting a dependency can reveal hidden wiring. Choose meaningful regressions rather than assertions that merely duplicate implementation. The supplied fixture explicitly selects the Record Identity Standard and exercises allowed/rejected/repeated behavior and assembled wiring; it does not prove a production database, network provider or UI.

## Constraints

The approved core and applicable rule/operation owners govern. Evidence, role names, available tools and example formats do not grant approval or consequential operations. Use actual current project inputs and preserve existing compatible authorization.

## Non-Goals

No universal role roster, evidence format, runtime, provider, branch ladder, language framework, or automatic publication.

## Related Artifacts

- [Python routes](README.md)
- [Fixture](../../../../../examples/python/README.md)
- [Verification](../../Verification/scope-and-negative-paths.md)
