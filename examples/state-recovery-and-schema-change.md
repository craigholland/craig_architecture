---
id: craig-architecture-state-recovery-example
title: Projection Recovery and Compatible Schema Change
summary: Shows a bounded current-view rebuild and a staged unit change with explicit
  concurrency and rollback limits.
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
- recovery
- schema-evolution
related:
- ../docs/Authoritative/Canon/Persistence/recovery-and-verification.md
- ../docs/Authoritative/Canon/Persistence/schema-evolution.md
- state-change-and-publication.md
- ../templates/schema-change-plan.md
supersedes: []
---

# Projection Recovery and Compatible Schema Change

## Purpose

Demonstrate how to bound a recovery claim and review a stored-data change without requiring a common storage framework.

## Scope

Two reasoned cases in the equipment service: rebuilding current availability and evolving a work-duration estimate. Their policies apply only here. The [recovery](../docs/Authoritative/Canon/Persistence/recovery-and-verification.md) and [schema](../docs/Authoritative/Canon/Persistence/schema-evolution.md) guides own reusable explanations. No recovery or migration commands are executed.

## Binding Decisions

### Case A: rebuild a current projection

Authoritative reservation books contain each equipment item's current active reservations and book revision. Availability is a derived snapshot view with a source revision. For this acceptance case, take a consistent canonical snapshot while booking writes are paused under authorized test coordination. The recovery target is the current availability at that snapshot, not every historical rendering.

Create a fresh derived target, map each book through the supplied view-rule version, and retain its source revision. Compare equipment membership, reservation identities/intervals, and revision against the canonical snapshot. Re-running the same snapshot under the same rule version produces the same domain answer. The canonical books remain unchanged.

| Condition | Expected finding |
| --- | --- |
| Derived view is missing or corrupt; canonical snapshot is intact | Current view is reconstructible for that snapshot and rule version. |
| A required canonical book is absent | Full target recovery is unresolved; do not silently declare success. |
| Historical revision/rule inputs were not retained | Exact historical renderings are not promised by this case. |
| Writes continue during a production rebuild | This paused-write case supplies no live-rebuild proof; use a coherent snapshot/change-catchup or another verified cutover contract. |
| Rebuild completes | Restore service only under its actual validation/cutover policy; process exit alone is insufficient evidence. |

A production system may choose a different recovery procedure. A backup restore, current refresh, and exact historical reconstruction are different claims. Restoring local state also needs reconciliation with any external effects already accepted after the restored recovery point.

### Case B: change stored units without inventing precision

Maintenance work owns a positive integer duration estimate. Version 1 stores `estimate_minutes`; version 2 will store `estimate_seconds`. Existing whole-minute values convert exactly by multiplication by 60 within the validated target range. Null means unknown in both versions; it is not zero. Invalid, overflowing, or ambiguous input is held for resolution rather than assigned a fabricated estimate.

| Phase | Stored/write policy | Compatibility and gate |
| --- | --- | --- |
| Expand | Add optional seconds representation; keep minutes authoritative. | Existing writers/readers continue. No new second-level precision yet. |
| Bridge and backfill | Deploy bridge writers to every active write path. They atomically update both fields and a work revision, maintaining exact equality for known values. Backfill uses the expected revision and source value; on conflict reload and re-evaluate. | Wait until old writers, batch jobs, and administrative paths are retired or controlled before declaring the equality invariant established. |
| Validate and cut over | Validate all supported rows, including unknown/invalid cases; seconds becomes authoritative while bridge writers maintain the exact minute representation. | Keep values restricted to positive multiples of 60 while old readers or lossless old-version rollback are supported. |
| Contract and permit new precision | Retire old readers and old-version rollback support; later remove the minute field through its authorized change. Permit arbitrary positive integer seconds within range. | Once values such as 90 seconds are accepted, exact rollback to whole minutes is unavailable without a new domain decision. Any retained minute field is then obsolete, not an authoritative value. No silent rounding. |

During backfill, a row changing from 5 to 7 minutes is not overwritten by a stale conversion of 5 minutes. The bridge writer and backfill guard share the actual competing-write boundary. If a backfill stops, its progress/selection rule permits resuming without rewriting a newer revision. A project may instead pause writers for a simpler bounded migration; the correct choice depends on its operational contract.

### Evidence and authority

An implementation would check fresh initialization, supported upgrades, all active writer paths, null/invalid/range cases, revision conflicts, interruption/resume, phase validation, and permitted recovery. It would test the actual engine behavior and preserve evidence for the authorized revision and environment. These are proposed acceptance cases, not executed tests.

Approval of the design or generation of a migration file does not authorize changing a shared database or deleting migration history. The project identifies its execution authority, stop conditions, and recovery owner. The [plan aid](../templates/schema-change-plan.md) can hold that bounded record without requiring a particular migration tool.

## Constraints

These examples make no universal full-rebuild, zero-downtime, automatic downgrade, or retention promise. Their meaningful unit and source-version choices matter more than matching field names.

## Non-Goals

No production adapter, executable migration, restore exercise, or release approval is supplied.

## Related Artifacts

- [Recovery and verification](../docs/Authoritative/Canon/Persistence/recovery-and-verification.md)
- [Schema evolution](../docs/Authoritative/Canon/Persistence/schema-evolution.md)
- [Publication example](state-change-and-publication.md)
- [Schema plan aid](../templates/schema-change-plan.md)
