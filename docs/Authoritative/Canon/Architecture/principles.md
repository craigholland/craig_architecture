---
id: craig-architecture-principles
title: Architectural Principles
summary: Explains approved core obligations through stable meaning, explicit ownership, reproducible behavior, and
  proportionate structure.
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
- architecture
- principles
- core-guidance
related:
- ../../Identity/core-profile-obligations.md
- boundaries-and-composition.md
- evolution-and-reviewability.md
- LocalContracts/local-contracts.md
- design-principles.md
- components-and-contracts.md
- behavior-and-state.md
supersedes: []
---

# Architectural Principles

## Purpose

Help a contributor decide where reasoning belongs and how to preserve it as a system changes.

## Scope

Language-agnostic explanation of the approved [core obligations](../../Identity/core-profile-obligations.md). That decision owns the minimum requirements. This document supplies definitions, rationale, and application guidance within them.

## Binding Decisions

### Stable meaning and ownership

The domain is the system's vocabulary, rules, and meaningful state changes. It can concern scheduling, engineering, simulation, records, or any other subject. A concept's owner defines its meaning and invariants. An invariant is a condition that valid state or behavior must preserve.

Application behavior coordinates a use case: obtain inputs, invoke domain behavior, request external capabilities, and report an outcome. Delivery receives and presents information. Infrastructure implements storage, transport, and provider mechanics. These are responsibilities; a small project can express several in one cohesive module while keeping dependencies inward.

Before adding a rule, locate its owner. Reuse it or deliberately change ownership rather than creating competing meanings. A dependency or component map should make the owners understandable.

Use [components and contracts](components-and-contracts.md) to map a system, and [design principles](design-principles.md) to evaluate cohesion and useful seams.

### Inward dependencies

A source dependency exists when a unit needs another unit's definitions or implementation to be understood, compiled, or loaded. Inner reasoning depends on its own vocabulary and required contracts. Outer mechanisms depend on that vocabulary and implement the contracts. Runtime calls can travel outward through a supplied implementation while source dependencies remain inward.

See [boundaries and composition](boundaries-and-composition.md). The approved dependency obligation applies during exploration and maturity.

### Canonical and derived state

Canonical state is authoritative for a stated concern. A derived representation is computed from identified sources for display, search, summary, or another purpose. Its owner explains refresh, reconciliation, or recovery when the concern exists. Convenient location does not establish authority.

An equipment register may own equipment status while a dashboard shows a summary. Refreshing the dashboard cannot silently decide the register's status. The project explains what happens when the display is stale; specific recovery guarantees remain a domain and consistency decision.

### Explicit behavior and external influences

An allowed transition describes valid starting conditions, resulting state, and failure outcome. Important transitions and rejected cases should be understandable independently of a screen or database schema.

When time, randomness, or an external observation affects the outcome, supply it through a defined boundary. A scheduling rule can accept an evaluation time rather than silently reading the machine clock. Repeating a decision with the same relevant inputs makes its reasoning reproducible. The boundary still describes real effects and failures.

[Behavior and state](behavior-and-state.md) develops transition, freshness, and effect reasoning without prescribing stronger universal guarantees.

### Proportionate structure

Use abstractions for actual consumers and meaningful variation. Required ownership does not dictate a package per responsibility. A useful contract expresses a caller's needed capability in its own vocabulary. A type introduced only to satisfy a diagram adds maintenance without showing that benefit.

| Question | Useful evidence |
| --- | --- |
| Who owns the rule? | Named concept/module and one current implementation of its meaning. |
| What must remain true? | Invariant, accepted transition, and rejected case. |
| What can change independently? | Boundary and substitution example. |
| What determines the result? | Explicit inputs and external observations. |
| Which state is authoritative? | Ownership and reconciliation choices. |
| How will structure mature? | A bounded gap or promotion decision tied to actual stability. |

## Constraints

Assess behavior, dependencies, and maintained contracts. Folder names alone do not demonstrate architecture. This explanation adds no stronger temporal, consistency, recovery, or delivery guarantee to the approved conditional obligations.

## Non-Goals

No universal domain model, inheritance hierarchy, package tree, runtime framework, or size threshold follows from these principles.

## Related Artifacts

- [Core obligations](../../Identity/core-profile-obligations.md)
- [Boundaries and composition](boundaries-and-composition.md)
- [Evolution and reviewability](evolution-and-reviewability.md)
- [Local contracts](LocalContracts/local-contracts.md)
- [Design principles](design-principles.md)
- [Components and contracts](components-and-contracts.md)
- [Behavior and state](behavior-and-state.md)
