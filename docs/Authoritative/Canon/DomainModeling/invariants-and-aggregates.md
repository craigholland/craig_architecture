---
id: craig-architecture-domain-invariants-and-aggregates
title: Invariants and Consistency Boundaries
summary: Explains aggregates, roots, coordination, concurrency, and the limits of
  structural models.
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
- domain-modeling
- core-guidance
related:
- ../../Identity/core-profile-obligations.md
- README.md
- behavior-and-construction.md
- work-and-events.md
supersedes: []
---

# Invariants and Consistency Boundaries

## Purpose

Connect important domain rules to the boundary that can preserve them through change.

## Scope

Use when related state changes must preserve an invariant. The [core](../../Identity/core-profile-obligations.md) requires explicit invariants, failures, consistency boundaries, and guarantees when coordinated changes matter. An aggregate is an optional way to organize that responsibility.

## Binding Decisions

### Begin with an invariant and operation

An invariant is a condition that must hold at its stated boundary. Distinguish it from a workflow goal that can temporarily remain unsatisfied. Describe an accepted change, a rejected change, and what observers may see while work is incomplete.

An **aggregate** groups state and behavior that need a common consistency boundary for specified operations. Its **root** is the controlled entry point for those changes and for references from outside. This is a modeling responsibility; it can be implemented with an object, module, function plus state, or another suitable construct.

Determine the boundary from the rules, workload, and required guarantees. A database row is not automatically an aggregate, and an ORM relationship graph is not automatically one transaction. A large graph can contain many independently owned concepts. Conversely, one invariant can require coordinated updates to several records. Domain ownership and physical placement remain distinct.

### Preserve the rule through every path

The root or equivalent owner exposes meaningful operations instead of permitting arbitrary external edits to protected state. Construction, import, administrative repair, and persistence rehydration need declared treatment of invariants. Storage constraints can reinforce the boundary, but they do not replace explanations of meaning and failure.

For example, preventing overlapping equipment reservations requires both an interval decision and a mechanism preventing competing writers from accepting incompatible changes. A unit test of a pure overlap function demonstrates its decision cases. It does not prove the store prevents two simultaneous accepts. The [booking map](../../../../examples/component-contract-map.md) distinguishes the domain rule, conditional-save contract, and actual adapter proof still needed.

### Coordinate across owners deliberately

Refer to another owner's concept through a stable reference and public contract. State which facts are observations and which guarantees the operation relies on. An equipment status snapshot is not a lock against later deactivation.

If cross-boundary atomicity is required, identify an implementation capable of it and how failure is observed. If temporary inconsistency is permitted, describe pending states, retries, duplicate handling, compensation, or reconciliation as applicable. Compensation is a later business action and may not undo every external consequence. A saga/process manager is an optional coordinator for a multi-step process; it does not manufacture atomicity.

Keep domain meaning explicit when the mechanism cannot meet the requirement. Report conflict, known failure, and an unknown outcome according to the actual contract. Hidden retry or an optimistic UI must not turn uncertainty into a false success claim.

## Constraints

Choose appropriate verification at the rule, application, and real integration boundaries. A mock store cannot prove real isolation, durability, recovery, or end-to-end effects. The implementation and project binding own those chosen guarantees.

## Non-Goals

No transaction-per-entity rule, aggregate size formula, universal saga, database type, or cross-context transaction ban is established.

## Related Artifacts

- [Domain route](README.md)
- [Components and contracts](../Architecture/components-and-contracts.md)
- [Booking map](../../../../examples/component-contract-map.md)
