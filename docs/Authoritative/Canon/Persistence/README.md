---
id: craig-architecture-persistence-navigation
title: State, Persistence, and Consistency Guidance
summary: Routes state ownership, storage, transactions, history, publication, schema
  change, and recovery decisions.
doc_class: authoritative
template_refs:
  metadata: base_metadata@1.0.0
  content: authoritative_content@1.0.0
status: active
created: '2026-12-02'
last_reviewed: '2026-12-03'
owners:
- craig-holland
tags:
- persistence
- navigation
- consistency
related:
- ../../Identity/core-profile-obligations.md
- ../../Identity/approval-and-deviation-policy.md
- ../../../../templates/state-boundary-decision.md
- ../../../../templates/schema-change-plan.md
- ../../../../examples/state-change-and-publication.md
- ../../../../examples/state-recovery-and-schema-change.md
- ../IdentityAndAuthority/README.md
- record-identity-standard.md
supersedes: []
---

# State, Persistence, and Consistency Guidance

## Purpose

Help a project choose state guarantees it can explain, implement, and verify without importing an unnecessary storage or messaging framework.

## Scope

Use these routes to decide what a write means, what a reader may rely on, or how to recover when the result is uncertain. The approved [core obligations](../../Identity/core-profile-obligations.md) own the minimum expectations. A relevant concern calls for an explicit guarantee and its evidence; it does not activate a selectable standard or stronger guarantee through a pattern name.

## Binding Decisions

### Choose the relevant route

| Change or concern | Read | Useful result |
| --- | --- | --- |
| Store a fact or add a read model | [Ownership and projections](state-ownership-and-projections.md#identify-authority-by-meaning). | Name the fact that settles the decision and what a stale display can show. Explain refresh separately from historical recovery. |
| Select a persistent record identity convention | [Record Identity Standard](record-identity-standard.md), [domain identity](../DomainModeling/identity-and-values.md). | Explicit selection of strict independent UUIDv4 uid identities, or an honest alternative binding. |
| Add or replace persistence | [Storage contracts](storage-contracts.md). | Express the inward consumer's required capability and map external storage shapes. |
| Protect related changes or competing writes | [Transactions and concurrency](transactions-and-concurrency.md#name-the-commit-boundary). | Identify what must commit together, what would count as a conflict, and what the actual integration can prove. |
| Select or apply the transaction ownership and resource-lifetime standard | [Selected transaction standard](transactions-and-concurrency.md#transaction-ownership-and-resource-lifetime-standard). | Bind participating resources and logical scopes; keep the selected failure and cleanup semantics intact. |
| Retain history or correct a fact | [Temporal storage](temporal-storage-and-correction.md), [domain time meaning](../DomainModeling/temporal-meaning.md). | Preserve the historical answers the domain actually needs. |
| A commit response was lost | [Rejection, conflict and uncertainty](transactions-and-concurrency.md#distinguish-rejection-conflict-and-uncertainty). | Decide what is known and how to reconcile the original operation before retrying; a timeout is not proof of rollback. |
| Send a message after changing state | [Publication and retries](publication-and-retries.md), [worked flow](../../../../examples/state-change-and-publication.md). | Distinguish commit, durable intent, provider acceptance, and effect completion. |
| Rename a field or change stored meaning | [Schema evolution](schema-evolution.md#review-the-semantic-delta); [identity retention](record-identity-standard.md#technical-requirements-in-the-selected-scope) when that standard is selected. | Identify what must survive the change, including existing record identities and references; coordinate readers, writers and recovery. |
| Claim recovery or supply evidence | [Recovery and verification](recovery-and-verification.md), [worked change/recovery case](../../../../examples/state-recovery-and-schema-change.md). | Define the promise, inputs, procedure, and meaningful check. |

Read the affected project's local contract and the relevant row. Use the [state-decision aid](../../../../templates/state-boundary-decision.md) for consequential choices not already explained by an owner. Use the [change-plan aid](../../../../templates/schema-change-plan.md) when a schema change has unresolved compatibility or recovery needs. A small project can record its decisions in a few paragraphs; separate artifacts or layers are unnecessary without a useful purpose.

### Start with observable behavior

1. Name the rule and state owner; trace one accepted and one rejected operation.
2. Identify facts that must change together and what other observers may see.
3. Choose storage, concurrency, and effect semantics meeting that need. State important uncertainty and failure behavior.
4. Explain derived views, history, migration, and recovery only where present.
5. Reconcile contracts and verify the actual boundary making each promise.

The core requires explicit consistency guarantees when changes are coordinated, effective/correction/preservation semantics when history matters, authoritative inputs and refresh/reconciliation/recovery expectations for derived representations, and a state/message relationship when reliable publication matters. A concern's presence triggers explanation; it does not automatically select a database, outbox, transaction mode, or historical model.

## Constraints

Examples bind their own illustrative policies. An in-memory demonstration or passing shape check cannot establish production isolation, durability, retention, or delivery. Added shared prescriptions follow the [approval policy](../../Identity/approval-and-deviation-policy.md); current implementation choices remain with project bindings.

## Non-Goals

No relational database default, universal rebuildability, ORM base, migration generator, outbox, event sourcing, or global transaction topology is prescribed.

## Related Artifacts

- [Core obligations](../../Identity/core-profile-obligations.md)
- [Domain modeling](../DomainModeling/README.md)
- [Identity and contextual authority](../IdentityAndAuthority/README.md)
- [State-decision aid](../../../../templates/state-boundary-decision.md)
- [All task routes](../../../README.md)
