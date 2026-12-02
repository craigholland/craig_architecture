---
id: craig-architecture-equipment-map-example
title: Equipment Booking Component Map
summary: Illustrates ownership, inward contracts, atomic booking decisions, derived availability, and explicit effect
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
- example
- components
- contracts
- state
related:
- ../docs/Authoritative/Canon/Architecture/components-and-contracts.md
- ../docs/Authoritative/Canon/Architecture/boundaries-and-composition.md
- ../docs/Authoritative/Canon/Architecture/behavior-and-state.md
- multi-boundary-change.md
supersedes: []
---

# Equipment Booking Component Map

## Purpose

Show a complete small architectural map that a project can adapt without inheriting its domain model or technology choices.

## Scope

An illustrative equipment-booking domain. The decisions below belong to this example. The guidance owner is [components and contracts](../docs/Authoritative/Canon/Architecture/components-and-contracts.md), interpreted within the approved core. Pseudocode and walkthroughs are explanatory; no production adapter or executed concurrency test is supplied here.

## Binding Decisions

### Domain and project choices

An equipment item has a stable `EquipmentId`. A reservation has a `ReservationId`, an equipment reference, an interval, and current state. An interval is half-open `[start, end)`, expressed in UTC instants with `end > start`. Adjacent reservations may touch at an endpoint; overlapping active reservations for the same equipment are rejected.

`ReservationBook` is the example's consistency boundary for active reservations of one equipment item. It carries a revision. This is an example choice, not a universal aggregate, inheritance tree, or naming convention. Equipment lifecycle and administrative authorization are separate concerns; the flow starts with an already-known equipment identifier and authorized caller. It makes no cross-component atomic claim about equipment deactivation.

### Ownership and contracts

| Component/surface | Owns | Public contract | Important limit |
| --- | --- | --- | --- |
| Equipment catalog | Equipment identity and descriptive facts. | Query a known equipment reference through its intended public surface. | A catalog observation is not a reservation or a live eligibility lock. |
| Reservations domain | Interval validity and overlap decisions; reservation/book meaning. | Decide addition or cancellation against the supplied book state. | No storage or UI imports. |
| Reservations application | Booking coordination and conflict handling. | `reserve(equipment_id, interval)` returns accepted, invalid interval, unavailable, concurrent change, storage unavailable, or commit outcome unknown. | Requires the project-authorized entry path. |
| Reservation book port | Persistence behavior needed by that application. | `load(equipment_id)` and `save_if_revision(book, expected_revision)`. | Save atomically compares/commits or reports conflict; failures distinguish known unavailability from an unknown commit outcome. |
| Availability view | A derived schedule display and freshness information. | Present reservations as of a supplied book revision. | Display availability never authorizes a booking. |
| Notice port/adapter | A request to attempt a booking notice and provider translation. | Report attempt outcome in application vocabulary. | Best-effort attempt only; no durable publication guarantee. |
| Outer composition | Selection and connection of store/notice implementations. | Construct the application with its required capabilities. | A container is optional. |

### Source dependencies

```text
Booking delivery ---------> Reservations application -------> Reservations domain
Reservations application -> Its reservation-book and notice ports
Store adapter ------------> Reservation-book port + domain mapping types
Notice adapter -----------> Notice port
Availability builder -----> Published reservation snapshot contract
Outer composition --------> Application + selected adapters
```

The application invokes its supplied store at runtime. That call does not create a source dependency from the port to the store adapter. If a catalog bridge is useful, it implements a consumer-owned lookup port and calls the catalog's public query; it does not expose catalog storage internals.

### Booking flow

```text
reserve(equipment_id, interval, books, notices):
    repeat at most two attempts:
        loaded = books.load(equipment_id)
        if loaded is unavailable:
            return storage_unavailable
        book, revision = loaded
        decision = book.decide_add(interval)
        if rejected(decision):
            return decision.reason
        result = books.save_if_revision(decision.new_book, revision)
        if result is commit_outcome_unknown:
            return commit_outcome_unknown
        if result is unavailable:
            return storage_unavailable
        if result is committed:
            notice_outcome = notices.attempt(decision.reservation)
            return accepted(decision.reservation, notice_outcome)
    return concurrent_change
```

The pure domain decision owns interval and overlap policy. The adapter owns the mechanism that atomically compares a revision and stores the new book. A conflicting save causes a fresh load and domain decision; it does not force stale state through. An adapter that silently overwrites a changed book violates this example's contract even if its method signatures match.

A notice failure after commit leaves the accepted reservation in place and is reported separately. A crash between commit and notice can lose the notice. A timeout can leave the caller uncertain whether a save committed; an unknown outcome is not treated as a clean conflict or retried automatically. Idempotent request replay and reconciliation of that uncertainty need a real project's declared policy. Applications requiring reliable publication choose and verify a stronger state/message relationship; this example supplies no outbox or delivery guarantee.

### Declared outcomes and evidence

| Case | Expected outcome | Verification surface |
| --- | --- | --- |
| End equals start | Invalid interval, no saved change. | Domain rule. |
| Active booking overlaps | Unavailable, no saved change. | Domain rule with supplied book. |
| End of one equals start of another | Accepted if no other overlap. | Half-open interval policy. |
| Store revision changes before save | Conflict, fresh decision, then success or bounded concurrent-change result. | Real adapter atomicity plus orchestration cases. |
| Save outcome is uncertain | Report commit outcome unknown without a blind retry or false rejection claim. | Adapter failure translation and application handling. |
| View shows a stale free interval | Authoritative book decides; view is not used to bypass it. | Application integration. |
| Notice provider fails after save | Reservation remains accepted; notice attempt failed. | Orchestration/provider translation. |

These are acceptance examples to implement and verify in an adopting project, not results claimed from executed tests here.

## Constraints

Local contracts for domain/application code identify consumer-owned ports and forbid concrete store/provider imports. Adapter contracts identify their real isolation and failure behavior. A fake store demonstrates a seam; it cannot prove a database implementation's atomicity. A project needing stricter authority freshness, history, recovery, or publication semantics records and checks those choices.

## Non-Goals

The example does not guarantee distributed equipment eligibility, exactly-once notice delivery, production persistence, a full temporal model, or a universal reservation/work hierarchy.

## Related Artifacts

- [Component guidance](../docs/Authoritative/Canon/Architecture/components-and-contracts.md)
- [Boundary guidance](../docs/Authoritative/Canon/Architecture/boundaries-and-composition.md)
- [Behavior and state](../docs/Authoritative/Canon/Architecture/behavior-and-state.md)
- [Change walkthrough](multi-boundary-change.md)
