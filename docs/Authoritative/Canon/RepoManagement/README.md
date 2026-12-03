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
- ../../../../examples/repository-operation-handoff.md
supersedes: []
---

# Repository Operations Decision Routes

## Purpose

Routes principals, target-scoped operations, audit and provider bindings through the existing authority owner.

## Scope

For readers determining who may act, on what target, and how to verify the result. The [operation authority owner](operation-authority.md) defines the boundary; concrete controls come from the project.

## Binding Decisions

| Need | Route |
| --- | --- |
| Determine what may be done | [Operation authority owner](operation-authority.md), actual assignment and [approval policy](../../Identity/approval-and-deviation-policy.md). |
| Describe who can execute | [Principals/permissions](principals-and-permissions.md). |
| Integrate a change | [Branches/integration](branches-and-integration.md), actual target/gates. |
| Explain or publish an action | [Audit/delivery](audit-and-delivery.md). |
| Delegate routine maintenance | [Bounded maintenance](delegated-maintenance.md). |
| Map to GitHub | [GitHub supplement](../Supplements/GitHub/README.md), project binding. |

Use the [binding aid](../../../../templates/repository-operation-binding.md) for project-specific choices and the [worked operation case](../../../../examples/repository-operation-handoff.md) to see operation, principal, target and result recorded together. Neither configures a provider or grants publication.

## Constraints

Use the actual operation, target, principal and assignment before acting. The routes and worked examples do not grant permission.

## Non-Goals

No default provider, branch ladder or automatic publication.

## Related Artifacts

- [Owner](operation-authority.md)
- [Binding aid](../../../../templates/repository-operation-binding.md)
- [Worked operation case](../../../../examples/repository-operation-handoff.md)
