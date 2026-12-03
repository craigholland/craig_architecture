---
id: craig-architecture-docs-authoritative-canon-supplements-python-readme
title: Python Implementation Routes
summary: Maps portable boundaries into Python packaging, contracts, composition and
  meaningful verification.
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
- packages-and-contracts.md
- models-wiring-and-tests.md
- orm-and-migrations.md
- ../../../../../examples/python/README.md
- implementation-standard.md
supersedes: []
---

# Python Implementation Routes

## Purpose

Maps portable boundaries into Python packaging, contracts, composition and meaningful verification.

## Scope

Practical explanation under the approved core and actual project assignment. Select mechanisms proportionately; additional profile or provider choices do not become universal obligations.

## Binding Decisions

Projects explicitly selecting the [Python implementation standard](implementation-standard.md) apply its native ownership, centralized domain-error, consolidated consuming-contract, absolute-import and Google-style production-docstring requirements to their covered active code. Bind source scope and exact namespace/areas locally. These are Python-specific requirements; they do not change the universal core or mandate a technology stack.

Use [packages/contracts](packages-and-contracts.md) for module and port design, [models/wiring/tests](models-wiring-and-tests.md) for behavior, and [ORM/migrations](orm-and-migrations.md) only for that selected stack.

| Concern | Practical stance |
| --- | --- |
| Repository/package shape | An installable `src/<package>` layout makes packaging assumptions visible; repositories and multi-app workspaces can differ. |
| Dependencies/configuration | Each independently packaged app/library owns its packaging/dependency configuration; shared code has an explicit public package boundary. |
| Public exports | Thin side-effect-free package surfaces; internal imports can use concrete sibling modules. |
| Core models | Plain classes/dataclasses/enums and explicit invariants where appropriate. |
| Boundary representations | Transport validation, ORM rows and SDK DTOs are mapped at their boundaries. |
| Ports | Consumer-owned narrow `Protocol`; `ABC` where nominal/shared behavior actually helps. |
| Wiring | Constructor/function dependencies selected in outer entry/bootstrap/test setup. |
| Import safety | No incidental live connections, server start or provider clients during model import. |
| Reviewability | Cohesion and missing concepts matter more than counts. Optional prompts: roughly 200–400 lines often manageable, 400–600 warrants inspection, above 600 or 7–10 mixed implementation files warrants deliberate shape review. No automatic rejection/quota. |
| Checks | Separate domain/orchestration/adapter/integration scope; configure lint/type/test/contract checks appropriate to the project. |

Ruff, mypy and pytest are useful conventional choices once adopted/configured; they are not asserted installed by this guide. Select exact invocations from actual project configuration. The [fixture](../../../../../examples/python/README.md) uses standard-library unittest and explicit wiring so its advertised commands can be demonstrated without imposing that toolset on every Python project.

## Constraints

The approved core and applicable rule/operation owners govern. Evidence, role names, available tools and example formats do not grant approval or consequential operations. Use actual current project inputs and preserve existing compatible authorization.

## Non-Goals

No universal role roster, evidence format, runtime, provider, branch ladder, language framework, or automatic publication.

## Related Artifacts

- [Packages/contracts](packages-and-contracts.md)
- [Models/tests](models-wiring-and-tests.md)
- [ORM](orm-and-migrations.md)
- [Fixture](../../../../../examples/python/README.md)
