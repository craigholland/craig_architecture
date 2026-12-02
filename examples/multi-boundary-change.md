---
id: craig-architecture-multi-boundary-change-example
title: Cross-Boundary Change Walkthrough
summary: Shows a bounded booking change through ownership discovery, local contract
  reconciliation, failure cases, and honest handoff.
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
- example
- local-contracts
- handoff
- architecture
related:
- component-contract-map.md
- ../docs/Authoritative/Canon/Architecture/LocalContracts/local-contracts.md
- ../docs/Authoritative/Canon/Architecture/evolution-and-reviewability.md
- ../docs/Authoritative/Canon/Architecture/LocalContracts/README.md
- local-contract-subtree.md
- local-contract-reconciliation.md
supersedes: []
---

# Cross-Boundary Change Walkthrough

## Purpose

Show how a contributor can carry a small cross-boundary change through useful work and verification without repeatedly asking for already-granted permission.

## Scope

An illustrative extension of the [equipment booking map](component-contract-map.md): add a read-only availability query. Example paths and excerpts describe a possible project; they are not live source folders or executed test results in this repository.

## Binding Decisions

### Task and acceptance

Expose a schedule view for a known equipment item. The result contains intervals and the reservation-book revision it represents. Existing booking decisions still use authoritative book state. The view is informational and makes no guarantee that a later booking will succeed.

Acceptance includes a populated schedule, an empty schedule, an unknown equipment reference, and a view whose revision is older than the current book. Existing invalid-interval, overlap, and revision-conflict behavior remains unchanged.

### Find owners before editing

| Surface | Example owner | Expected change |
| --- | --- | --- |
| Public query/result | Reservations application. | Add a read-only snapshot operation and result vocabulary. |
| Domain rules | Reservations domain. | Reuse interval and book meaning; no new booking rule. |
| Storage mapping | Store adapter implementing the inward port. | Supply the needed snapshot through the declared contract. |
| View/presentation | Availability delivery/view code. | Translate the snapshot and show its as-of revision. |
| Composition | Outer startup/test setup. | Wire the read capability if the chosen representation needs it. |
| Local guidance | Nearest parent/child contracts. | Reconcile changed public surface and cross-folder assumptions. |

Read project guidance, the nearest contracts, the existing booking code, storage mapping, and relevant checks. Confirm actual paths rather than manufacturing this example's directory tree. If the query already has an owner, extend it instead of adding a parallel implementation.

### Preserve the dependency seam

The application receives an inward-owned read capability or uses an already suitable public book contract. Its response is a domain-safe snapshot with a revision. The database query/row shape stays in the adapter. Presentation receives the intended query result rather than importing the adapter's private model.

### Reconcile affected contract sections

An application contract can change from:

```text
Public surface: reserve and cancel equipment bookings.
Cross-folder assumption: delivery invokes booking operations and maps declared results.
```

to:

```text
Public surface: reserve/cancel bookings; query an informational schedule snapshot.
Cross-folder assumption: delivery preserves the snapshot's as-of revision and does
not treat displayed availability as permission to bypass reserve's domain decision.
```

The adapter contract adds the actual read behavior and its freshness/error expectations. The delivery contract updates its input/output mapping and stale-view presentation. Existing invariant and dependency sections remain governing; weakening them to accommodate a convenient private import is a standards question, not ordinary reconciliation.

Do not append "task completed" to known gaps. Remove resolved limitations from that section and place current responsibilities in their appropriate sections. A parent contract may cover all three surfaces if it remains coherent.

### Review without rewriting a rule

If an existing parent already describes the informational snapshot, revision semantics, and allowed dependencies accurately, record that review without a forced prose edit. If the proposed implementation imports private database rows directly into presentation, preserve the boundary and use the public snapshot mapping instead. Editing Allowed Dependencies to excuse the private import would change the rule rather than repair the violation.

The [reconciliation cases](local-contract-reconciliation.md) distinguish this from ordinary updates to current exports, paths, or commands. The small [actual subtree](local-contract-subtree.md) demonstrates coherent parent coverage in this repository.

### Verify the assembled result

Run the project's actual commands. A useful evidence set covers query outcomes, stale-view behavior, preserved booking invariants, adapter translation, and the delivery mapping. Record the checked revision or input fingerprints, commands, results, omissions, and actor. A mocked adapter does not prove the real database's behavior.

This repository validates the walkthrough's document structure and references. It does not contain the imagined application's runnable tests, so it advertises none.

### Handoff and decision boundary

Summarize the actual change, affected contracts, checks, and residual limits. Adding an informational read route within an authorized task is ordinary delivery. Changing the meaning to guaranteed real-time availability, relaxing a dependency invariant, or accepting a requirement departure needs the relevant owning decision. Continue independent authorized work while that dependent decision is resolved.

## Constraints

The example follows the approved core and [local-contract guidance](../docs/Authoritative/Canon/Architecture/LocalContracts/local-contracts.md). Existing project authority remains scoped; an agent's implementation capability and a passing check do not create new authority.

## Non-Goals

No named role roster, new agent session, hosted CI workflow, universal task ladder, or real project retrofit is assumed.

## Related Artifacts

- [Equipment booking map](component-contract-map.md)
- [Local contracts](../docs/Authoritative/Canon/Architecture/LocalContracts/local-contracts.md)
- [Focused contract routes](../docs/Authoritative/Canon/Architecture/LocalContracts/README.md)
- [Evolution and reviewability](../docs/Authoritative/Canon/Architecture/evolution-and-reviewability.md)
