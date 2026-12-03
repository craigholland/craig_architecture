---
id: craig-architecture-docs-authoritative-canon-verification-scope-and-negative-paths
title: Behavior, Invariants and Negative Paths
summary: Selects proof at domain, orchestration, adapter and assembled boundaries.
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
- verification
- core-guidance
related:
- ../Architecture/behavior-and-state.md
- ../Planning/task-contracts-and-intake.md
- ../Persistence/README.md
- ../IdentityAndAuthority/README.md
supersedes: []
---

# Behavior, Invariants and Negative Paths

## Purpose

Selects proof at domain, orchestration, adapter and assembled boundaries.

## Scope

Practical explanation under the approved core and actual project assignment. Select mechanisms proportionately; additional profile or provider choices do not become universal obligations.

## Binding Decisions

Start with what the change promises, the invariant it preserves and the failure that would matter. A matching type/signature and a passing happy path can coexist with invalid state. Exercise correct-shaped but unauthorized, stale, inconsistent, duplicated, wrongly ordered, empty or boundary-valued input when those concerns exist.

| Scope | Useful evidence | Common blind spot |
| --- | --- | --- |
| Domain | Allowed/rejected transitions, identity/value meaning, units, ordering and deterministic injected time/randomness. | Framework validation hides a missing domain invariant. |
| Orchestration | Explicit fakes for contracts; decisions, calls, failure translation and effect order. | A fake accepts an operation or shape the real adapter rejects. |
| Adapter/persistence | Actual mapping, exceptions, constraints, transactions and selected backend behavior. | In-memory success implies production-dialect behavior. |
| Assembled path | Real caller → contract → concrete implementation → returned state/effect. | Several local passes imply integration. |
| User/operator flow | Relevant rendered/operational states and understandable recovery. | Source inspection implies visible usability. |

Test repeated actions, retry/cardinality, same identifier with changed authority/context, time boundaries and concurrent changes when those semantics apply. Their exact guarantees come from the domain/state/authority owners; the testing guide does not invent them. For example, if evidence records must be distinct per legitimate action, a unique domain identifier alone is insufficient to prove distinct record identity.

Choose focused regressions for meaningful defects and broader checks for affected boundaries. Avoid tests that only repeat the implementation. Identify setup, fixtures and check definitions; separate unavailable evidence from a pass. Scope visual, security, performance, migration or recovery work to material changed risks rather than mechanically run every possible tool.

## Constraints

The approved core and applicable rule/operation owners govern. Evidence, role names, available tools and example formats do not grant approval or consequential operations. Use actual current project inputs and preserve existing compatible authorization.

## Non-Goals

No universal role roster, evidence format, runtime, provider, branch ladder, language framework, or automatic publication.

## Related Artifacts

- [Behavior owner](../Architecture/behavior-and-state.md)
- [Planning acceptance](../Planning/task-contracts-and-intake.md)
- [State routes](../Persistence/README.md)
- [Authority routes](../IdentityAndAuthority/README.md)
