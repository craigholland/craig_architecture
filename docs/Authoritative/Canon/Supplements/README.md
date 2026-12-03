---
id: craig-architecture-docs-authoritative-canon-supplements-readme
title: Language and Technology Supplements
summary: Routes selected stack mechanisms without redefining the portable architecture.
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
- supplements
- core-guidance
related:
- ../../Identity/core-profile-obligations.md
- ../Architecture/README.md
- ../../../../examples/python/README.md
supersedes: []
---

# Language and Technology Supplements

## Purpose

Routes selected stack mechanisms without redefining the portable architecture.

## Scope

Practical explanation under the approved core and actual project assignment. Select mechanisms proportionately; additional profile or provider choices do not become universal obligations.

## Binding Decisions

| Selected concern | Route | Scope |
| --- | --- | --- |
| Python application/library | [Python](Python/README.md) | Packaging, models, contracts, wiring, imports and tests. |
| SQLAlchemy/Alembic | [ORM/migrations](Python/orm-and-migrations.md) | Metadata, registry, mapping, sessions, generation/review and a temporary SQLite fixture. |
| TypeScript and React UI | [Frontend](Frontend/README.md) | Boundary types, state, components, styling and actual experience evidence. |
| Vite, Tailwind or Tauri | [Frontend tooling/desktop](Frontend/styling-tooling-and-desktop.md) | Conditional mechanisms only when selected by the project. |
| GitHub | [Provider supplement](GitHub/README.md) | App/permission reach, PR operations, protections and audit limits. |
| Agent runtime files | [Runtime projections](AgentRuntime/README.md) | Source mapping, generated versus manual ownership and truthful discovery. |

Choose only relevant supplements; they do not require one language, framework or shared domain hierarchy. Exact supported versions, package tools, commands and deployment belong in the project binding and local contracts. The supplied [Python fixture](../../../../examples/python/README.md) has a declared tested environment; frontend/runtime descriptions are bounded guidance rather than executed compatibility claims.

The architecture/core owners remain authoritative for portable meaning. Extra conventional defaults or mandatory stack profiles need their own adopting decision. A framework feature does not settle domain identity, participation, consistency or authority.

## Constraints

The approved core and applicable rule/operation owners govern. Evidence, role names, available tools and example formats do not grant approval or consequential operations. Use actual current project inputs and preserve existing compatible authorization.

## Non-Goals

No universal role roster, evidence format, runtime, provider, branch ladder, language framework, or automatic publication.

## Related Artifacts

- [Core](../../Identity/core-profile-obligations.md)
- [Architecture](../Architecture/README.md)
- [Python fixture](../../../../examples/python/README.md)
