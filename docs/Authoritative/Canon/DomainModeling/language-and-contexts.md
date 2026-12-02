---
id: craig-architecture-domain-language-and-contexts
title: Domain Language and Contexts
summary: Explains shared vocabulary, bounded contexts, model ownership, and deliberate
  translation between meanings.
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
- domain-modeling
- core-guidance
related:
- ../../Identity/core-profile-obligations.md
- README.md
- identity-and-values.md
- invariants-and-aggregates.md
supersedes: []
---

# Domain Language and Contexts

## Purpose

Keep important words connected to a clear meaning, owner, and behavior.

## Scope

Use when a project introduces concepts or integrates models with different purposes. The [core](../../Identity/core-profile-obligations.md) requires clear vocabulary, ownership, public contracts, and boundary translation. Context-mapping patterns are optional ways to explain those relationships.

## Binding Decisions

### Choose the scope of meaning

A domain is the subject of the project. A subdomain is a problem area within it. A **bounded context** is a scope in which a model and its vocabulary have an agreed meaning and owner. A shared language connects domain discussion, documentation, examples, and implementation within that scope; it need not force the same word to mean the same thing everywhere.

An equipment catalog may describe an asset's serial number; booking cares about reservable time; maintenance cares about accepted work and findings. All can refer to the same equipment identity without sharing one object with every field. State which identifiers cross boundaries and who owns each fact and rule. A shared identifier alone does not grant update rights or transactional consistency.

Contexts, components, aggregates, modules, and deployments are different views. A context can contain several consistency boundaries and modules. Two contexts can share a process. A service split does not establish good model boundaries by itself.

### Make integration deliberate

| Pattern | Applicable problem | Choice and cost |
| --- | --- | --- |
| Published language | Consumers need a stable shared exchange meaning. | Define identifiers, fields, versions, missing values, and failures independently of private schemas. |
| Translation boundary, also called an anti-corruption layer | External terms would distort the receiving model. | Translate into local concepts; reject or preserve ambiguity explicitly. Mapping code needs an owner. |
| Customer/supplier agreement | One model supplies capabilities another depends on. | Negotiate contracts and change expectations; source ownership remains explicit. |
| Conformist integration | A consumer deliberately adopts a supplier's exchange meaning. | Accept the constraints and coupling in that scope; do not mistake private internals for a supported contract. |
| Shared kernel | A small part truly has shared meaning and coordinated ownership. | Share only that part and agree how changes are reviewed. A common library of unrelated models creates wider coupling. |
| Open host service | Multiple consumers need a supported integration surface. | Publish a coherent protocol with a named owner and evolution policy. This does not require network deployment. |

A concise table of producer, consumer, exchanged meaning, translation, freshness, and failure is often enough. The [worked context map](../../../../examples/domain-context-map.md) demonstrates this without a shared domain base class.

### Check behavior across the seam

Trace an example through both vocabularies. Check identity translation, units, unknown values, stale observations, and incompatible contract changes. A valid message shape does not prove the receiver may interpret or act on every value. Translate source claims into local evidence with their limits intact.

## Constraints

Do not introduce contexts or abstractions without meaningful consumers. Reuse an existing owner or deliberately revise ownership before duplicating a rule. Private database joins are not substitutes for a public integration agreement.

## Non-Goals

No enterprise-wide vocabulary, mandatory context-map diagram, shared model package, or one-context-per-service rule is established.

## Related Artifacts

- [Domain route](README.md)
- [Components and contracts](../Architecture/components-and-contracts.md)
- [Context example](../../../../examples/domain-context-map.md)
