---
id: craig-architecture-state-boundary-decision-aid
title: State Boundary Decision Aid
summary: Provides a concise record of state ownership, promised guarantees, failure
  semantics, and boundary evidence.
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
- authoring-aid
related:
- ../docs/Authoritative/Canon/Persistence/README.md
- domain-model-decision.md
- schema-change-plan.md
supersedes: []
---

# State Boundary Decision Aid

## Purpose

Help a project explain a consequential state decision without requiring a document for every table or an implementation for every possible guarantee.

## Scope

A content aid for the [persistence guidance](../docs/Authoritative/Canon/Persistence/README.md). Use an existing owning document where practical. This is not a native ontology template, new class, or mandatory schema.

## Binding Decisions

### Record the applicable meaning

Start with the operation, owner, accepted outcome, and rejection. Link established rules rather than copying them. Include only applicable concerns:

| Concern | Useful record |
| --- | --- |
| Authority | Facts/rules owned here; identifiers; other owners and public contracts. |
| State/representation | Authoritative versus derived data; source/version, freshness, and uncertainty. |
| Commit/competition | Facts changing together; actual transaction boundary; guards, conflicts, retries, and unknown outcomes. |
| History | Effective/recorded time, correction, preservation, and the queries that must remain possible. |
| Effects | Intent, dispatch, provider acceptance, completion; durable linkage if promised; duplication/order/reconciliation. |
| Evolution/recovery | Supported stored versions and active consumers; migration, retention, reconstruction inputs, limits. |
| Evidence/authority | Relevant real checks, input state, unproved assumptions, operation authorization, review/decision route. |

Choose a representation meeting the stated need and note a simpler alternative when useful. A concern absent from the project needs no placeholder framework. An unresolved guarantee is a visible gap with bounded dependent work.

### Trace one failure

Choose a failure relevant to the promise: competing write, lost commit response, process loss after commit, duplicate message, missing recovery input, or interrupted backfill. Explain what is known, what remains outstanding, who detects it, and how the operation resolves without inventing success.

## Constraints

The aid records decisions and evidence; it does not establish guarantees or grant authority. Keep declared requirements separate from optional mechanisms and unexecuted acceptance cases.

## Non-Goals

No required outbox, database, recovery class taxonomy, or extra approval ceremony per stored model is introduced.

## Related Artifacts

- [Persistence routes](../docs/Authoritative/Canon/Persistence/README.md)
- [Domain decision aid](domain-model-decision.md)
- [Schema-change aid](schema-change-plan.md)
