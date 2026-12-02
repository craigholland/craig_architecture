---
id: craig-architecture-local-contracts
title: Local AI Contracts
summary: Explains scoped local contracts, reconciliation, dependencies, and runnable
  verification.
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
- local-contracts
- governance
- verification
- core-guidance
related:
- ../../../Identity/core-profile-obligations.md
- ../../../Identity/approval-and-deviation-policy.md
- ../../../../../templates/local-contract.md
- ../../../Identity/repository-authoring.md
- ../../../../../examples/multi-boundary-change.md
- README.md
supersedes: []
---

# Local AI Contracts

## Purpose

Make the guidance needed for a change discoverable near the owned code or artifacts.

## Scope

Application guidance for maintained local contracts in the approved [core obligations](../../../Identity/core-profile-obligations.md) and [approval policy](../../../Identity/approval-and-deviation-policy.md). Those decisions own the requirements. The authoring aid and repository binding illustrate working shapes. Use the [focused decision routes](README.md) for scope, reconciliation, evidence, and automation detail.

## Binding Decisions

### Discovery and ownership

Use discoverable `__ai__.md` contracts for owned areas. Start at root guidance and follow more specific contracts along the path being changed. A parent can cover a coherent subtree. Additional contracts help when responsibilities or dependency rules need distinct ownership, rather than merely because a directory exists.

Describe scope, responsibility, allowed dependencies, public surfaces, cross-folder assumptions, known gaps, and verification. Identify coverage and exclusions. Use a selective file index where it helps orientation.

### Rules and facts

A rule defines a boundary or invariant. A fact describes implementation, such as a public entry point or command. Both require accurate maintenance, with different change authority.

Renaming a public command requires reconciling usage and consumers. Permitting a forbidden dependency changes a rule and needs its owning authority's decision. A local contract cannot authorize itself to weaken inherited requirements.

### Reconcile sections

Read an affected section as a whole and make it correct as a current contract. Rewrite, merge, relocate, or remove stale bullets. Separate responsibilities from unresolved gaps and completed-task history.

If reviewed guidance remains accurate, it can stay unchanged; record the relevant review in the normal handoff/evidence surface. A source edit alone does not require a manufactured prose change.

After a public-surface change, inspect cross-folder assumptions. Update the contract with implementation and relevant verification. Neither a timestamp nor a history bullet substitutes for reconciliation.

### Runnable checks and evidence

Give actual commands with prerequisites, working directory, and scope. A useful check examines behavior or boundaries that could regress. Explain omissions and manual assessment needs. Embedded commands are instructions for authorized contributors; reading them does not authorize arbitrary execution.

Evidence identifies checked state, commands/results, actor, and limits. Distinguish local author runs, CI, and independent review. A check pass is evidence about that check, not blanket architectural approval.

### Practical adherence

A small subtree can use a short parent contract and a few meaningful commands. Link to detailed procedures at their owner. Keep local guidance focused on what is needed to change that area safely. State the next action when a check fails or a rule needs a governing decision.

The [cross-boundary change walkthrough](../../../../../examples/multi-boundary-change.md) shows how public-surface, adapter, and delivery assumptions can be reconciled together without turning known gaps into a completion log.

## Constraints

Local guidance refines applicable authority within scope. Different models or technology do not alone require a deviation. Departures follow the approval policy; unmet core obligations remain visible gaps.

## Non-Goals

No contract in every directory, mandatory CI provider, identical section names across projects, full mechanical inventory, or embedded changelog is required.

## Related Artifacts

- [Focused contract routes](README.md)
- [Core obligations](../../../Identity/core-profile-obligations.md)
- [Approval policy](../../../Identity/approval-and-deviation-policy.md)
- [Authoring aid](../../../../../templates/local-contract.md)
- [Repository layout binding](../../../Identity/repository-authoring.md)
- [Change walkthrough](../../../../../examples/multi-boundary-change.md)
