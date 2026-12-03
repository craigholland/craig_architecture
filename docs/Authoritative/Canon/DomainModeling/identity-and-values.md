---
id: craig-architecture-domain-identity-and-values
title: Identity, Values, and Provenance
summary: Distinguishes continuity, descriptive values, identifiers, representations,
  and the provenance of claims.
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
- core-guidance
related:
- ../../Identity/core-profile-obligations.md
- README.md
- temporal-meaning.md
- participants-and-relationships.md
- ../Persistence/record-identity-standard.md
supersedes: []
---

# Identity, Values, and Provenance

## Purpose

Preserve what makes a concept the same thing while allowing its characteristics and representations to change.

## Scope

Use when continuity, comparison, measurement, imported claims, or derived answers affect domain behavior. Identity and value-object patterns explain choices within the [core](../../Identity/core-profile-obligations.md); neither is a required class taxonomy.

## Binding Decisions

### Identity follows continuity

An entity is a concept whose continuity matters independently of its current attributes. A person can change a name; an accepted work item can change assignee. Decide which changes preserve identity, which create a new thing, and how merges, duplicates, external aliases, and deletion affect references when those operations exist.

A database primary key is a storage mechanism. A domain identifier expresses continuity in a stated namespace. They may coincide, but the choice needs to preserve meaning. Natural keys, scoped sequence numbers, opaque strings, and UUIDs have different tradeoffs. Avoid using a mutable display name as identity merely because it is convenient. A local identifier is not automatically globally meaningful or proof of authenticity.

The separately selected [Record Identity Standard](../Persistence/record-identity-standard.md) imposes strict independent UUIDv4 `uid` primary identities and related rules within its covered persistence scope. It does not change the core's general domain-identity choices above.

### Values express comparison

A value is distinguished by its relevant attributes rather than independent continuity. A value object groups such meaning with its equality and validity rules. It can be represented by a record, validated scalar, tuple, class, or equivalent language facility. Replacing a value can express a change without giving the value a lifecycle of its own.

Examples include a booking interval, an amount with currency, or a measurement with unit. Choose equality, normalization, precision, rounding, valid ranges, and missing/unknown semantics according to the domain. `10 centimetres` and `0.1 metres` may compare equal after an explicitly chosen conversion; their original representations can still matter as evidence. An empty string, zero, false, and unknown need not mean the same thing.

Immutability can make values easier to reason about; copying or controlled mutation can also preserve their semantics. An object with an identifier and persistence history is not a value object simply because it contains dates or several fields. An immutable record can also represent an identified historical fact.

### Keep representations distinct

A transport data-transfer object describes an exchange shape. A persistence record describes storage. A domain model describes the concepts and behavior needed for decisions. They can share a simple representation where that preserves ownership and inward dependencies; they need not be the same type or object graph.

At a boundary, translate foreign identifiers, enums, dates, units, optional fields, and unknown values deliberately. Import paths and factories should preserve the same important invariants as interactive paths. Do not turn an unspecified external value into a domain assertion silently.

### Preserve the meaning of evidence

Provenance describes where a claim came from: source identity, observation/import time, relevant version, transformation, or evidence reference as needed. Creation/update timestamps alone do not explain the source of a fact or when it was valid. A derived answer can need input versions and a rule version; a disposable display can need only a freshness statement. Choose proportionate detail and do not claim reproducibility unless the necessary inputs and rules are available.

## Constraints

Do not confuse identity with permission, provenance with correctness, or a projection with authoritative state. Explain consequential effective/recorded-time distinctions using [temporal meaning](temporal-meaning.md). A universal audit envelope or complete reconstruction guarantee is not implied.

## Non-Goals

No identifier algorithm, common entity base, mandatory value-object library, or separate type for every primitive is required.

## Related Artifacts

- [Domain route](README.md)
- [Temporal meaning](temporal-meaning.md)
- [Identity/history example](../../../../examples/domain-identity-and-history.md)
