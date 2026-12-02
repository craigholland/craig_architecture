---
id: craig-architecture-persistence-publication-and-retries
title: State Changes, Publication, and Retries
summary: Distinguishes durable intent, commit, provider acceptance, delivery, duplicate
  handling, and reconciliation.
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
- transactions-and-concurrency.md
- ../../../../examples/state-change-and-publication.md
supersedes: []
---

# State Changes, Publication, and Retries

## Purpose

Make outgoing communication mean exactly what the project promises when state changes and external effects can fail independently.

## Scope

Use when state changes lead to messages, notices, or provider operations. The [core](../../Identity/core-profile-obligations.md) requires a state/message relationship with relevant failure and duplicate-effect handling when reliable publication matters. Mechanism and strength remain project choices.

## Binding Decisions

### Name the promised milestone

| Milestone | Meaning | What it does not prove |
| --- | --- | --- |
| Domain decision | Reasoning accepted an operation against supplied inputs. | State has committed. |
| Committed state | The chosen storage boundary reports the promised committed change. | A separate provider received a message. |
| Durable intent | The publication obligation is retained under the chosen recovery contract. | Dispatch, acceptance, or recipient processing completed. |
| Provider acceptance | The provider acknowledged its stated responsibility. | Every intended consumer applied the effect or a human saw it. |
| Effect completion | The defined recipient/consumer outcome has evidence. | Different effects or observers share the same guarantee. |

Choose the relevant milestones and failure behavior. Best-effort notification can be a valid local choice when its loss is acceptable and stated. A reliable-publication promise needs a mechanism and recovery path that actually bridge the selected state/effect boundary.

### Choose a mechanism matching the promise

An in-memory buffer or post-commit callback can defer dispatch while a process survives. It can still lose an obligation after commit or dispatch an event from a failed operation if exception/rollback paths are wrong. A broker client's flush acknowledges only that client's defined transport boundary; it does not merge a database commit with recipient effects.

A transactional outbox retains publication intent with the state change in one supported commit boundary, then dispatches it separately. An equivalent recoverable change-capture or reconciliation mechanism may meet a project's promise. The name of the pattern is less useful than identifying retained inputs, atomic boundaries, outstanding-work detection, and actual crash behavior.

An outbox usually allows repeated dispatch after a crash between provider acceptance and recording success. Consumer deduplication, operation receipts, or idempotent provider contracts can bound duplicate effects where needed. Describe their key scope, retention, expiry, payload consistency, and atomic relation to the effect. Transport deduplication alone does not prove business-effect deduplication.

### Walk the failure windows

| Failure point | Question the contract must answer when relevant |
| --- | --- |
| Before state commit | Can an outward message escape for a change that never committed? |
| After commit before dispatch | How is outstanding intent found after a process loss? |
| After provider acceptance before local acknowledgement | Can retry duplicate the effect, and how is that handled? |
| Consumer crashes during processing | Which effect and receipt facts commit together, or how are they reconciled? |
| Reordered, missing, or incompatible messages | Does processing need ordered deltas, complete snapshots, resynchronization, or rejection? |
| Permanent failure or expired retention | Who sees the unresolved obligation, and what is its terminal/recovery policy? |

Keep stable intent/operation identity separate from per-attempt identity where retries need it. Do not mark a provider timeout as definite non-delivery unless the provider contract proves that. A timeout can leave an unknown outcome needing lookup or reconciliation.

### Keep authority and content owners clear

An output owner supplies the relevant version/content; a notification capability owns recipient resolution, provider translation, attempts, and delivery facts as assigned. Publication eligibility and recipient authorization come from their governing owner. A queued intent is not permission to publish any later content or use stale authority silently.

## Constraints

State the boundary and assumptions of any at-least-once, ordered, or duplicate-effect claim. Exactly-once wording needs a precise bounded meaning and evidence; a broker setting or a passing unit test cannot establish it across unrelated systems. Dispatch progress requires its declared worker/provider availability and recovery policy.

## Non-Goals

No universal outbox, broker, event-sourcing model, recipient policy, retry schedule, or end-to-end delivery guarantee is prescribed.

## Related Artifacts

- [Persistence route](README.md)
- [Transactions and uncertainty](transactions-and-concurrency.md)
- [Worked publication flow](../../../../examples/state-change-and-publication.md)
