---
id: craig-architecture-design-principles
title: Design Principles in Practice
summary: Defines practical responsibility, substitution, interface, and dependency reasoning within the approved
  core.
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
- design
- solid
- core-guidance
related:
- ../../Identity/core-profile-obligations.md
- boundaries-and-composition.md
- components-and-contracts.md
- evolution-and-reviewability.md
supersedes: []
---

# Design Principles in Practice

## Purpose

Provide concrete design questions for changing a system while preserving understandable behavior and dependencies.

## Scope

Explanatory design vocabulary within the approved [core obligations](../../Identity/core-profile-obligations.md). The questions below guide judgment; they add no universal class hierarchy, abstraction count, package structure, or new minimum obligation.

## Binding Decisions

### Cohesion and responsibility

A responsibility is a coherent concern that owns a kind of decision or behavior. Cohesion describes how well a unit's contents support that concern. A single responsibility is not necessarily a single method or tiny file. A reservation policy can contain several related checks; it becomes harder to govern when it also parses web requests and chooses an email provider.

Ask what causes the unit to change and who owns that change. Keep related reasoning together. Split when independent concerns and consumers make the current unit difficult to understand, test, or evolve. File length alone cannot answer that question.

### Stable seams and variation

A stable seam separates a consumer's needed behavior from an implementation choice. Open/closed reasoning asks whether a known kind of variation can be supplied at that seam without rewriting stable reasoning. For example, a storage adapter can change while a reservation rule retains its meaning.

This does not prohibit editing existing code. Change an incorrect or evolving contract deliberately. An unused plugin system or extension point is not evidence of useful extensibility. Extract a seam when an actual consumer and capability justify it.

### Behavioral substitution

Substitution means an implementation preserves the behavior its consumer is entitled to rely on. A matching method signature is insufficient when units, ordering, error meaning, mutation, or failure behavior differ.

Liskov substitution reasoning applies wherever one implementation replaces another, including functions and message handlers without inheritance. A replacement should not demand stronger preconditions or provide weaker promised outcomes. A read-only lookup that sometimes creates a new domain record changes the contract even if its return type matches.

Use a positive case and a relevant failure case to evaluate substitution. Keep provider-specific exceptions at the adapter boundary. The project chooses which operational guarantees its contract actually promises; calling two implementations interchangeable does not prove those guarantees.

### Consumer-focused interfaces

Interface segregation keeps a consumer's required capability small enough to understand. A read-only equipment lookup need not expose account administration, deletion, or transport configuration. Splitting a broad interface can make both permissions and test substitutes clearer.

Avoid splitting into ceremonial one-method types when the concepts and consumers are still the same. A small function parameter can be an adequate contract.

### Dependency inversion and composition

Dependency inversion gives the inner consumer ownership of the capability vocabulary while outer code supplies the implementation. A contract lives with the reasoning that needs it, or at an explicitly owned inward seam. Concrete implementations are selected in outer composition.

These five forms of reasoning are commonly named Single Responsibility, Open/Closed, Liskov Substitution, Interface Segregation, and Dependency Inversion, collectively SOLID. Their meanings are defined here; using the names does not require another publication. Responsibility separation, inward source dependencies, consumer-owned ports, and replaceable adapters are the relevant Clean Architecture and Hexagonal Architecture concepts in this guide.

### From principle to a change

| Observation | Investigate | Useful evidence |
| --- | --- | --- |
| A service combines unrelated policies | Missing domain owners or excessive coordination. | A clearer owner and preserved accepted/rejected cases. |
| Replacing a provider changes a domain rule | Leaked provider vocabulary or behavior. | Translation at the adapter and a consumer-owned contract. |
| Every implementation needs unrelated methods | Interface scope exceeds consumer needs. | Smaller meaningful capability with actual consumers. |
| A fake passes while a real adapter surprises callers | Contract semantics or failure behavior are incomplete. | Shared behavioral expectations plus adapter-specific checks. |
| A helper chain conceals a decision | Cohesion or naming is weak. | A named concept whose inputs, outcomes, and owner are visible. |

## Constraints

These principles support the approved obligations; they do not waive inward dependencies during exploration or imply that every concern must begin fully abstracted. Apply them to observable behavior and actual consumers.

## Non-Goals

No inheritance requirement, design-pattern quota, framework, or mechanical score follows from this vocabulary.

## Related Artifacts

- [Core obligations](../../Identity/core-profile-obligations.md)
- [Boundaries and composition](boundaries-and-composition.md)
- [Components and contracts](components-and-contracts.md)
- [Evolution and reviewability](evolution-and-reviewability.md)
