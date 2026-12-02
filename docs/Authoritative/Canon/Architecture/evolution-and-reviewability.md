---
id: craig-architecture-evolution-and-reviewability
title: Evolution and Reviewability
summary: Explains migration-friendly exploration, cohesive work, and evidence of preserved behavior.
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
- evolution
- reviewability
- core-guidance
related:
- ../../Identity/core-profile-obligations.md
- principles.md
- LocalContracts/local-contracts.md
supersedes: []
---

# Evolution and Reviewability

## Purpose

Help projects learn quickly while preserving a path to stable ownership and maintainable structure.

## Scope

Explanation of deliberate evolution, bounded work, local contracts, and verification in the approved [core obligations](../../Identity/core-profile-obligations.md). Resource maturity is a judgment, not an agent role, runtime mode, or approval state.

## Binding Decisions

### Explore and exploit

An exploratory resource is still being discovered: its vocabulary, behavior, or use may change. Keep it easy to revise and constrain how broadly other code depends on it. A stable resource is understood enough for stronger contracts, invariant checks, and wider reuse. Different resources can have different maturity in one project.

Use evidence rather than a score: repeated use, settled vocabulary, known failure cases, consistent ownership, and an understood dependency surface. A successful prototype alone does not establish readiness for broad reuse.

### Migration-friendly exploration

A pure structure temporarily colocated with application behavior may be easy to move as its meaning stabilizes. Stable policy entangled with a provider SDK is harder to extract because the wrong vocabulary becomes part of the rule.

Keep provisional placement explicit, preserve the dependency invariant, and describe relevant unresolved gaps in the local contract. As understanding stabilizes, move the rule to its intended owner and update consumers and checks together. A working simplification cannot authorize reversed dependencies.

### Cohesion and bounded changes

A cohesive file or folder has an understandable concern and useful local contract. When unrelated rules, helper chains, or exceptions obscure that concern, assess boundaries before adding more detail. Counts and sizes are investigation signals, not universal thresholds.

A bounded task has an intended outcome, affected surfaces, preserved contracts, verification, and integration owner. Assess the assembled change. Passes for individual pieces alone do not establish their combined behavior.

### Practical sequence

1. Find the concept owner, contract, consumers, and observed behavior.
2. State the intended outcome and important accepted/rejected cases.
3. Make the smallest coherent change preserving dependency direction.
4. Reconcile affected current-contract sections with implementation.
5. Run relevant checks and assess the assembled result.
6. Hand off actual evidence, gaps, and decisions outside the task's authority.

Evidence identifies the state checked and checks performed. A local pass remains author verification unless independent review actually occurred.

## Constraints

Maturity language never weakens an invariant. Known gaps describe unresolved limitations; completed work belongs in planning, review, release, or version history. A date refresh does not demonstrate reconciliation.

## Non-Goals

No universal work hierarchy, branch ladder, line limit, agent roster, or maturity formula is imposed.

## Related Artifacts

- [Core obligations](../../Identity/core-profile-obligations.md)
- [Principles](principles.md)
- [Local contracts](LocalContracts/local-contracts.md)
