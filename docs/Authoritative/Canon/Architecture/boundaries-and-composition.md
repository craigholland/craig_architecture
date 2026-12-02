---
id: craig-architecture-boundaries-and-composition
title: Boundaries and Composition
summary: Explains inward dependencies, consumer-owned capabilities, boundary translation, and outer composition.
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
- architecture
- boundaries
- composition
- core-guidance
related:
- ../../Identity/core-profile-obligations.md
- principles.md
- evolution-and-reviewability.md
- components-and-contracts.md
- ../../../../examples/component-contract-map.md
supersedes: []
---

# Boundaries and Composition

## Purpose

Show how core behavior can remain independent of delivery, storage, and provider implementations while using them.

## Scope

Application of the approved inward-dependency and external-capability [core obligations](../../Identity/core-profile-obligations.md). This explanation does not prescribe a language or deployment shape.

## Binding Decisions

### Responsibility map

| Responsibility | Owns | Boundary signal |
| --- | --- | --- |
| Domain | Vocabulary, stable rules, invariants, meaningful transitions. | Rules can be explained without transport or persistence representations. |
| Application | Use-case coordination and needed capabilities. | Work is expressed in system terms. |
| Delivery | External request/response shape, presentation, entry handling. | Translate at the interface. |
| Adapter | Storage, transport, or provider implementation. | Map implementation data/errors to the owned contract. |
| Composition | Concrete selection, construction, connection. | Startup or test setup supplies capabilities explicitly. |

A port is an inward-owned contract for an external capability. It can be a function signature, protocol, interface, message boundary, or another suitable mechanism. The consumer owns its vocabulary and required behavior; an adapter supplies the implementation.

### Source dependencies and runtime calls

Source dependencies point toward inner definitions:

```text
Delivery implementation --------> Application behavior -------> Domain reasoning
External adapter --------------> Inward-owned capability contract
Application behavior ----------> Its required capability contract
Outer composition -------------> Application + selected adapters
```

There is no source arrow from the capability contract to its adapter. At runtime, the application can call the supplied adapter through the contract. Invocation order and definition ownership answer different questions.

### An illustrative boundary

Consider a tool that reserves equipment for an interval. Its rule rejects an interval whose end is not after its start. Its application asks whether equipment is available and stores an accepted reservation. Storage can be a database implementation or a test fake.

```text
reserve(equipment_id, start, end, reservation_store):
    interval = validate_interval(start, end)
    if not reservation_store.is_available(equipment_id, interval):
        return Rejected("unavailable")
    reservation = make_reservation(equipment_id, interval)
    reservation_store.save(reservation)
    return Accepted(reservation)
```

The store contract uses equipment IDs, intervals, and reservations. The database adapter maps rows and failures into that vocabulary. Delivery maps incoming payloads and outgoing results. Composition supplies the chosen store.

This is illustrative pseudocode, not a concurrency design. A real reservation system chooses how competing requests and coordinated changes are handled under the conditional core obligation. An availability query followed by a save does not itself guarantee exclusive booking.

The [worked component map](../../../../examples/component-contract-map.md) gives a separate example with an explicit revision-conflict contract, unknown-outcome handling, and stated notice limits. Use [component guidance](components-and-contracts.md) to locate the owners of those decisions.

### Translation

Translate external representations at their owned boundary: request payloads, database rows, provider errors, or transport statuses. An inner outcome can identify a meaningful rejection without importing a transport error class.

A shared concept can cross a boundary deliberately. Translation does not require copying every value into a ceremonial type. Ask whether the core retains control of meaning when the external representation changes.

### Composition and verification

A startup function, command entry, worker bootstrap, or test setup selects and connects implementations. Parameters and small factories suffice for a simple graph. A container, when useful, remains an outer implementation choice.

Consumers receive their needed capabilities. Hidden global lookup makes dependencies harder to inspect and substitute. Exercise a changed capability with a substitute and a failure case, then check the adapter's actual translation in its own context.

## Constraints

Provisional placement during exploration preserves inward source dependencies. A concrete provider type imported by inner reasoning remains an outward dependency behind a friendly module name. Public contracts describe consumer needs rather than automatically copying provider APIs.

## Non-Goals

No `ports` directory, interface for every class, container, service deployment per component, or particular storage technology is required.

## Related Artifacts

- [Core obligations](../../Identity/core-profile-obligations.md)
- [Principles](principles.md)
- [Evolution and reviewability](evolution-and-reviewability.md)
- [Components and contracts](components-and-contracts.md)
- [Worked component map](../../../../examples/component-contract-map.md)
