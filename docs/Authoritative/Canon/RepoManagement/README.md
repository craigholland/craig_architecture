---
id: craig-architecture-docs-authoritative-canon-repomanagement-readme
title: Repository Operations Decision Routes
summary: Routes principals, target-scoped operations, audit and provider bindings
  through the existing authority owner.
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
- repomanagement
- core-guidance
related:
- operation-authority.md
- ../../../../templates/repository-operation-binding.md
- ../../Identity/repository-operations.md
supersedes: []
---

# Repository Operations Decision Routes

## Purpose

Routes principals, target-scoped operations, audit and provider bindings through the existing authority owner.

## Scope

Practical explanation under the approved core and actual project assignment. Select mechanisms proportionately; additional profile or provider choices do not become universal obligations.

## Binding Decisions

| Need | Route |
| --- | --- |
| Determine what may be done | [Operation authority owner](operation-authority.md), actual assignment and [approval policy](../../Identity/approval-and-deviation-policy.md). |
| Describe who can execute | [Principals/permissions](principals-and-permissions.md). |
| Integrate a change | [Branches/integration](branches-and-integration.md), actual target/gates. |
| Explain or publish an action | [Audit/delivery](audit-and-delivery.md). |
| Delegate routine maintenance | [Bounded maintenance](delegated-maintenance.md). |
| Map to GitHub | [GitHub supplement](../Supplements/GitHub/README.md), project binding. |

Portable semantics, provider mechanisms and project selections remain distinct. No role roster or broad credential supplies authority by itself. The [binding aid](../../../../templates/repository-operation-binding.md) and [worked operation case](../../../../examples/repository-operation-handoff.md) make the choices concrete.

This repository's [operational binding](../../Identity/repository-operations.md) records the scoped authoring/local-commit assignment, separately authorized pushes, and unestablished hosted controls. It does not create a release workflow or a new standing right to publish.

## Constraints

The approved core and applicable rule/operation owners govern. Evidence, role names, available tools and example formats do not grant approval or consequential operations. Use actual current project inputs and preserve existing compatible authorization.

## Non-Goals

No universal role roster, evidence format, runtime, provider, branch ladder, language framework, or automatic publication.

## Related Artifacts

- [Owner](operation-authority.md)
- [Binding aid](../../../../templates/repository-operation-binding.md)
- [Local binding](../../Identity/repository-operations.md)
