---
id: craig-architecture-domain-modeling-navigation
title: Domain Modeling Guidance
summary: Routes modeling decisions to applicable patterns, representation alternatives,
  and self-contained examples.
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
- domain-modeling
- navigation
- pattern-selection
related:
- ../../Identity/core-profile-obligations.md
- ../../Identity/approval-and-deviation-policy.md
- ../../../../templates/domain-model-decision.md
- ../../../../examples/domain-context-map.md
- ../../../../examples/domain-identity-and-history.md
- ../../../../examples/domain-work-lifecycle.md
- ../Persistence/README.md
- ../IdentityAndAuthority/README.md
- semantic-type-ownership.md
supersedes: []
---

# Domain Modeling Guidance

## Purpose

Help a project explain its own concepts and behavior with the smallest model that preserves their meaning.

## Scope

Use these language-independent routes when a change alters what a concept means, who can participate, what must remain true, or which past fact a decision depends on. The approved [core obligations](../../Identity/core-profile-obligations.md) own the minimum requirements; the patterns here are choices, and example policies apply only within their examples.

## Binding Decisions

### Start from the decision

| Concern or change | Short reading route | Useful result |
| --- | --- | --- |
| Choose the semantic owner of a native type | [Semantic type ownership](semantic-type-ownership.md), actual consumers and local contract. | Domain meaning versus service validation, infrastructure representation and exclusively private state. |
| Two teams use the same word differently | [Language and contexts](language-and-contexts.md), [context example](../../../../examples/domain-context-map.md). | Meaning, owner, and translation at each boundary. |
| A thing changes but remains the same thing | [Identity and values](identity-and-values.md). | Continuity, equality, identifiers, and provenance. |
| A participant acts in different capacities or a link has business meaning | [Participants and relationships](participants-and-relationships.md), [history example](../../../../examples/domain-identity-and-history.md). | Capacity and relationship semantics without a universal role framework. |
| Past facts or later corrections change an answer | [Temporal meaning](temporal-meaning.md), [history example](../../../../examples/domain-identity-and-history.md). | Effective periods, correction, preservation, and query meaning. |
| Several changes must succeed together | [Invariants and aggregates](invariants-and-aggregates.md). | A consistency boundary and observable failure/conflict behavior. |
| Decide where a rule, factory, or store contract belongs | [Behavior and construction](behavior-and-construction.md). | Domain decisions separated from coordination and external mechanics. |
| Accepted work has variants, assignments, outputs, or events | [Work and events](work-and-events.md), [work example](../../../../examples/domain-work-lifecycle.md). | Decide whether a request became accepted work, an output needs its own lifecycle, or an event records a fact rather than delivery. |

For a small change, pick the row that explains the difference between an accepted operation and a rejected one. Read the project's owning contract. Use the [model-decision aid](../../../../templates/domain-model-decision.md) only for consequential choices not already explained by an owner. A short section in an existing binding can suffice.

### A practical modeling pass

1. Describe one accepted operation, one rejection, and the concepts needed to distinguish them.
2. Find each concept's vocabulary and rule owner before adding another model.
3. Identify only the concerns present: continuity, capacity, meaningful associations, history, coordination, projections, or reliable publication.
4. Choose a representation and state the invariants it preserves. Simple records, functions, algebraic variants, tables, modules, composition, and inheritance are available choices.
5. Trace external data into domain meaning and decisions into owned state and effects. Reconcile affected local contracts.
6. Verify the behavior at its actual boundary; record the limits of evidence.

### Apply the core proportionately

The core requires explicit concepts and owners, important invariants and failures, inward dependencies, and supplied external influences. When relevant it also requires distinguishing identity/capacity, relationship meaning, consequential history, coordinated changes, derived state, and reliable publication. It does not require every project to implement every pattern in this index.

If a concern is absent, no placeholder model is needed. If it is present but unresolved, explain the gap and bound dependent work. A familiar class name or framework cannot stand in for a domain decision.

## Constraints

These guides do not add universal storage, authorization-freshness, temporal-preservation, or message-delivery guarantees beyond the approved core. A project chooses and verifies the semantics its domain requires. Added shared prescriptions follow the [approval policy](../../Identity/approval-and-deviation-policy.md).

## Non-Goals

No common object ancestry, Party/Role/Activity schema, UUID policy, required DDD framework, folder layout, or exhaustive model inventory is prescribed.

## Related Artifacts

- [Core obligations](../../Identity/core-profile-obligations.md)
- [Architecture guidance](../Architecture/README.md)
- [Storage and consistency guidance](../Persistence/README.md)
- [Identity and contextual authority](../IdentityAndAuthority/README.md)
- [Model decision aid](../../../../templates/domain-model-decision.md)
- [All task routes](../../../README.md)
