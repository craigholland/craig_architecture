---
id: craig-architecture-persistence-transactions-and-concurrency
title: Transactions, Concurrency, and Uncertain Outcomes
summary: Connects invariants to commit boundaries, competing-write protection, conflicts,
  and recoverable uncertainty.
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
- persistence
- state
- core-guidance
related:
- ../../Identity/core-profile-obligations.md
- README.md
- ../DomainModeling/invariants-and-aggregates.md
- publication-and-retries.md
- ../../../../examples/state-change-and-publication.md
supersedes: []
---

# Transactions, Concurrency, and Uncertain Outcomes

## Purpose

Make coordinated changes preserve their promised meaning when operations overlap or fail.

## Scope

Use when several writes or competing operations affect an invariant. The [core](../../Identity/core-profile-obligations.md) requires identifying consistency boundaries and their guarantees. This guide explains choices without selecting a universal transaction topology or isolation level.

## Binding Decisions

### Name the commit boundary

State which facts must become visible together and which temporary inconsistencies are permitted. A transaction can group storage changes within its real boundary; one application method or shared ORM session does not automatically include every database, broker, or provider call. Define success at the point the promised operation is accepted, committed, or completed, as appropriate.

Identify who starts, commits, aborts, and retries the operation. Constraints and storage mechanisms reinforce the domain rule rather than define it accidentally. If a guarantee is needed across owners, agree on its meaning and an implementation capable of it; otherwise state the coordination limits.

### Protect against competing decisions

| Mechanism | Useful problem | Limit to account for |
| --- | --- | --- |
| Conditional write/version comparison | Reject updating a state that changed since it was read. | All writes affecting the protected invariant must participate in the guard. |
| Uniqueness/check/exclusion constraints | Reject invalid stored combinations expressible by the store. | Scope, null behavior, existing rows, and actual database semantics matter. |
| Locks or serialized command handling | Control competing access to the relevant state. | Identify the actual lock/partition boundary, failure, and ordering behavior. |
| Stronger transaction isolation | Preserve a chosen set of transaction observations. | The actual store, query pattern, conflicts, and retry contract determine the result. |

An application-level check followed by an unguarded write can allow both writers to pass against old state. A process-local lock does not necessarily cover other processes. A revision for one reservation does not prevent overlap across different reservations unless their shared invariant is protected. The [booking map](../../../../examples/component-contract-map.md) uses a per-equipment book revision for that reason.

### Distinguish rejection, conflict, and uncertainty

An invalid interval is a domain rejection. A revision conflict means the supplied state no longer supports the attempted change. Known storage unavailability can mean no commit happened if the contract establishes that fact. A lost response after a commit request can leave the outcome unknown. Report what is known instead of interpreting every timeout as rollback.

For retryable operations, select a stable operation identity and define whether the same request returns its earlier result, is rejected as a duplicate, or performs a new operation. Verify that a reused identity with different intent is handled explicitly. Idempotency means repeated requests have the intended repeated-operation behavior within a stated scope; it is not a blanket exactly-once claim.

Bound retries, re-evaluate required preconditions after conflict, and resolve unknown outcomes through the selected receipt/status/reconciliation contract. Retrying a changed domain decision as if it were the original intent can create an unintended operation.

### Coordinate beyond one boundary

Where temporary inconsistency is accepted, describe pending work, detection, retries, reconciliation, and compensation as applicable. Compensation is a new domain action; it may not erase an external effect. A workflow coordinator can track progress but does not create atomicity by itself.

## Constraints

Verify representative competing operations and injected failures against the actual integration making the promise. Pure rule tests and mock stores cannot establish real isolation, commit durability, or the impossibility of duplicate external effects.

## Non-Goals

No global transaction, universal serializable isolation, required lock scheme, saga, or operation receipt schema is prescribed.

## Related Artifacts

- [Persistence route](README.md)
- [Domain consistency](../DomainModeling/invariants-and-aggregates.md)
- [Publication and retries](publication-and-retries.md)
- [Publication example](../../../../examples/state-change-and-publication.md)
