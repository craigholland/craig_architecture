---
id: craig-architecture-docs-authoritative-canon-supplements-python-packages-and-contracts
title: Python Packages, Ports and Import Safety
summary: Explains installable boundaries, structural versus nominal contracts and
  safe public exports.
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
- ../../../../../examples/python/README.md
- ../../Architecture/boundaries-and-composition.md
- models-wiring-and-tests.md
- implementation-standard.md
supersedes: []
---

# Python Packages, Ports and Import Safety

## Purpose

Explains installable boundaries, structural versus nominal contracts and safe public exports.

## Scope

Practical explanation under the approved core and actual project assignment. Select mechanisms proportionately; additional profile or provider choices do not become universal obligations.

## Binding Decisions

Repository docs/tools/tests and Python runtime packages serve different purposes. A `src/<package>` layout and tests outside the installed namespace can expose missing installation assumptions. In a multi-app repository, give deployable apps their own packaging/entrypoints and explicitly package genuinely shared code. Avoid peer-private imports and accidental repository-root/PYTHONPATH dependencies.

Under the [selected Python standard](implementation-standard.md), consolidate all application-defined Protocols in a cohesive application-owned contracts area, grouped by responsibility and subject with clear consuming ownership. Infrastructure implements them; services depend on them through explicit composition. `typing.Protocol` expresses structural capabilities without requiring implementations to inherit the port. An abstract base class is useful when shared behavior, nominal identity or a real registration lifecycle is intended. Neither choice proves semantic substitution: exception vocabulary, transaction scope, units and returned state must still match the consumer's contract.

Type annotations are not runtime input validation. Even runtime-checkable protocols primarily inspect available members rather than validate every type or invariant. Use explicit boundary validation/domain construction and relevant tests; do not treat `isinstance` against a protocol as proof a payload or authority is valid.

Expose a curated public package surface through thin `__init__.py`/`__all__` where useful. Use absolute imports under the existing declared package namespace, including sibling/export modules and tests; leading-dot imports are prohibited in the selected scope. Do not alter packaging/namespaces or add PYTHONPATH workarounds to change import spelling. Do not turn package imports into engine/session/client creation or a service locator.

Treat circular imports as a clue to ownership: move a shared concept inward, extract a small consuming contract, or split responsibilities. Type-only imports and postponed annotations address actual typing needs; they do not excuse reversed dependency direction. Local imports can serve outer plugin/bootstrap seams without becoming a general way to conceal core cycles.

The fixture separates domain concepts/errors, consuming `contracts`, application sequencing, adapters and outer bootstrap to make a small real dependency path visible. Those module names are illustrative, not required project folders.

## Constraints

The approved core and applicable rule/operation owners govern. Evidence, role names, available tools and example formats do not grant approval or consequential operations. Use actual current project inputs and preserve existing compatible authorization.

## Non-Goals

No universal role roster, evidence format, runtime, provider, branch ladder, language framework, or automatic publication.

## Related Artifacts

- [Fixture](../../../../../examples/python/README.md)
- [Portable boundaries](../../Architecture/boundaries-and-composition.md)
- [Models/wiring](models-wiring-and-tests.md)
