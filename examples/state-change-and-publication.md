---
id: craig-architecture-state-publication-example
title: Reservation Commit and Recoverable Publication
summary: Demonstrates atomic state and intent, uncertain commits, repeated dispatch,
  snapshot ordering, and proof limits.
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
- persistence
- publication
- consistency
related:
- ../docs/Authoritative/Canon/Persistence/publication-and-retries.md
- ../docs/Authoritative/Canon/Persistence/transactions-and-concurrency.md
- component-contract-map.md
- state-recovery-and-schema-change.md
supersedes: []
---

# Reservation Commit and Recoverable Publication

## Purpose

Show one coherent stronger publication choice and the failure cases its implementation would need to establish.

## Scope

An illustrative extension of the [equipment booking map](component-contract-map.md). The base map promises a best-effort notice; this example explicitly adds recoverable publication of reservation-book snapshots as a separate project choice. It does not retroactively give the base example a durable notice guarantee. No database, broker, dispatcher, or crash test is implemented here.

## Binding Decisions

### Chosen boundary and promise

`ReservationBook(EQ-42)` owns non-overlapping active reservations and a monotonically increasing revision. An authorized reserve request supplies operation key `K-9` and a stable representation of its intent. This example promises that a committed reserve operation and its snapshot-publication obligation survive the specified application-process crashes while the committed store remains recoverable. It does not promise survival of losing all retained storage or a fixed delivery time.

The selected store contract atomically commits three facts in one real transaction:

1. The book update, guarded by its expected revision.
2. An operation receipt binding K-9 to that exact intent and the committed result.
3. Outbox intent `Q-11` containing the complete public snapshot at book revision 11, with stable message identity and schema version.

All book writers participate in the revision guard. Receipt keys are unique in this application's declared operation namespace. Duplicate intent with K-9 returns its recorded result; different intent with K-9 is rejected. Receipt retention covers the supported retry window. Reuse after that window is outside the duplicate-request guarantee unless the project adds a longer retention policy.

### Trace the operation

Load revision 10, evaluate the interval rule, and attempt the three-fact commit for revision 11. A conflict causes reloading and re-evaluation, preserving the original request's intent. A lost commit response produces an unknown outcome; query the receipt using K-9 before treating the operation as new. If no committed receipt is yet observable, retry uses the same key and transactional uniqueness/guard rules rather than assuming definite rollback.

A dispatcher finds committed outstanding intents. It sends Q-11 and records the provider's acceptance separately. A crash after acceptance but before that record can cause the same Q-11 to be sent again. Failed/ambiguous attempts remain detectable under the declared retry/reconciliation policy. Progress assumes an available store, workers, compatible consumers, and provider service; permanent failure remains visible instead of being called delivered.

### Apply the derived snapshot

The availability consumer maintains a derived view for each equipment identifier. Its selected transaction applies the complete snapshot and its source revision together. A higher revision replaces the view; an identical same-revision snapshot is ignored; a lower revision is ignored. Different content at the currently retained book revision is an integrity conflict surfaced for reconciliation. Unsupported schema versions are held as unresolved work.

This ordering rule works because messages contain complete snapshots from one versioned owner. If revision 12 arrives before 11, revision 12 already contains the relevant state; ignoring 11 loses no required delta. Incremental events would need different gap/order handling. The consumer does not use this potentially stale view to authorize a reserve operation.

### Expected failure cases

| Failure or input | Expected outcome under the chosen contracts |
| --- | --- |
| Crash before the transaction commits | None of book update, receipt, or outbox intent commits. |
| Competing reservations read revision 10 | At most one commits at revision 11; the loser re-evaluates against current state. |
| Commit succeeds but the response is lost | K-9's committed receipt recovers the result; no new operation identity is invented. |
| Crash after commit before dispatch | Q-11 remains discoverable as outstanding intent. |
| Provider accepts, dispatcher crashes before marking acceptance | Q-11 can repeat; this is not exactly-once transport. |
| Consumer commits the view but crashes before acknowledging receipt | Repeated Q-11 leaves the same derived state under the version guard. |
| Q-12 arrives before Q-11 | Apply complete snapshot 12; ignore older 11. |
| Consumer schema is unsupported | Do not falsely mark processing complete; expose unresolved work. |

### Evidence needed from an implementation

Exercise these windows against the actual transactional store and dispatcher/consumer integrations. Check receipt-key conflicts, rollback, unknown outcomes, retained intent after restart, repeated sends, same-current-version content conflicts, and receipt-retention limits. A fake transaction, in-memory queue, or prose table cannot prove them.

Provider acceptance is not recipient completion. Applying a view once under its transaction does not prevent duplicate unrelated email/SMS/payment effects. Those effects require their own explicitly bounded contracts and evidence if present. The projection is derived; rebuilding it does not mutate authoritative bookings.

## Constraints

The strong atomic boundary is an example assumption requiring a capable store and real checks. Publication eligibility, actor authority, and recipient access follow their own policy. No global transaction across catalog retirement, booking, broker, and recipient is claimed.

## Non-Goals

No universal outbox requirement, fixed retry schedule, exactly-once external effect, or production-readiness result is supplied.

## Related Artifacts

- [Publication guidance](../docs/Authoritative/Canon/Persistence/publication-and-retries.md)
- [Transactions and uncertainty](../docs/Authoritative/Canon/Persistence/transactions-and-concurrency.md)
- [Booking map](component-contract-map.md)
- [Recovery/schema example](state-recovery-and-schema-change.md)
