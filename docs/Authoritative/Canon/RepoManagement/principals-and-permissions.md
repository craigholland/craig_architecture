---
id: craig-architecture-docs-authoritative-canon-repomanagement-principals-and-permissions
title: Repository Principals and Permission Boundaries
summary: Explains stable actors, runtime identities, operation families and enforcement
  limits.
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
- ../Supplements/GitHub/README.md
- ../../../../templates/repository-operation-binding.md
supersedes: []
---

# Repository Principals and Permission Boundaries

## Purpose

Explains stable actors, runtime identities, operation families and enforcement limits.

## Scope

Practical explanation under the approved core and actual project assignment. Select mechanisms proportionately; additional profile or provider choices do not become universal obligations.

## Binding Decisions

A principal is the visible identity acting on a repository provider. A runtime/session is an execution instance. A role is accountability. A credential enables operations. These can map differently; one role per bot or one bot per worker is not required.

Bind permitted operation and target together: read/local edit, ref push, work-item mutation, ordinary comment, formal review, metadata update, merge, tag/release, automation change and administration are distinct families. Identify conditions and reserved decisions. An API permission may be broader than the assignment; technical capability cannot expand allowed work.

Where useful, choose provider scoping that reflects actual boundaries: repository/installation reach, allowed operations, protected targets, approval/check requirements and bounded bypass. Least privilege, revocable/short-lived access and separate principals can reduce the consequences of mistakes. Their exact topology/lifetime/control bundle is a selected project/provider policy, not a universal roster supplied here.

State enforcement limitations honestly. Two prompt roles sharing a broad credential have an instruction boundary; that alone does not prove provider isolation or independent review. A provider's permission names may combine operations that project policy separates. Record compensating handling and unresolved enforcement gaps rather than assert an impossible restriction. Credential payloads need not be copied into the binding.

Preserve existing scoped authorization. When authority is missing, prepare the concrete result and request the eligible decision; do not ask repeatedly for covered routine actions.

## Constraints

The approved core and applicable rule/operation owners govern. Evidence, role names, available tools and example formats do not grant approval or consequential operations. Use actual current project inputs and preserve existing compatible authorization.

## Non-Goals

No universal role roster, evidence format, runtime, provider, branch ladder, language framework, or automatic publication.

## Related Artifacts

- [Authority owner](operation-authority.md)
- [GitHub mapping](../Supplements/GitHub/README.md)
- [Binding aid](../../../../templates/repository-operation-binding.md)
