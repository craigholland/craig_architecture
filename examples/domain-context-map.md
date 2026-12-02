---
id: craig-architecture-domain-context-map-example
title: Equipment Context Map
summary: Demonstrates shared references, separate models, published meaning, translation,
  and stale observations.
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
- domain-modeling
- contexts
related:
- ../docs/Authoritative/Canon/DomainModeling/language-and-contexts.md
- component-contract-map.md
- domain-work-lifecycle.md
supersedes: []
---

# Equipment Context Map

## Purpose

Show how several models can refer to the same equipment without sharing one inheritance hierarchy or private storage schema.

## Scope

An illustrative equipment service with catalog, bookings, and maintenance. Policies below belong to this example. The [context guide](../docs/Authoritative/Canon/DomainModeling/language-and-contexts.md) owns the reusable explanation. This is a reasoned walkthrough, not an implemented distributed system.

## Binding Decisions

### Owners and meanings

| Context | Owns | Meaning of its equipment reference |
| --- | --- | --- |
| Catalog | Equipment identity, serial number, descriptive revisions, and catalog retirement. | `EquipmentId` identifies a continuing asset; changing its label preserves identity. |
| Bookings | Reservation intervals, conflicts, and reservation lifecycle. | A known `EquipmentId` plus a catalog observation; it does not own catalog fields. |
| Maintenance | Accepted inspection work, assignments, and findings. | A known `EquipmentId` and observed description tied to the work; it does not own bookings. |

The catalog publishes `EquipmentDescription(equipment_id, revision, label, retired, observed_at)` in a supported exchange language. Its owner defines field meanings and version compatibility. The three contexts share the identifier's namespace and exchange contract, not a mutable equipment object. Each context can use records, objects, or functions locally.

### One integration

An external asset supplier sends `asset_tag` and status `DISCONTINUED`. The catalog adapter translates a registered supplier tag into `EquipmentId`. It records `DISCONTINUED` as supplier availability evidence; that word does not mean the local asset is retired. Unknown tags or statuses return an explicit unresolved mapping result. The adapter does not invent a new local asset or retire one silently.

The catalog is the supplier of a published language to bookings and maintenance; consumers negotiate changes to required fields. The supplier adapter is a translation boundary protecting local meaning. A shared identity/exchange definition can remain a small coordinated kernel if the owners choose that arrangement. No shared domain superclass is needed.

### Trace and limits

1. Catalog revision 7 labels `EQ-42` as `Portable projector`; maintenance work records that reference and observation.
2. Revision 8 corrects the label. New displays can use revision 8; the work's earlier observation remains identifiable if explaining it matters.
3. Bookings receives revision 8 before catalog retirement at revision 9. The observation alone cannot prevent booking against later retirement.

This example's booking policy allows acceptance based on the supplied catalog observation and claims only the reservation consistency shown in the [booking map](component-contract-map.md). It promises no live cross-context retirement lock. A project requiring that guarantee must choose a stronger coordination contract and verify it.

### Expected cases

| Case | Expected meaning |
| --- | --- |
| Label changes | Equipment identity and existing references continue. |
| Supplier discontinues a product | Local equipment is not silently retired. |
| Supplier tag has no mapping | Translation returns unresolved identity; no unsupported domain assertion. |
| Older catalog observation | Its revision/freshness limit remains visible to the consumer. |
| Consumer edits a private catalog table | It violates the declared ownership boundary. |

## Constraints

The exchange shape does not imply separate databases, network services, atomic retirement coordination, or full historical reconstruction. Actual adapters need appropriate integration checks.

## Non-Goals

No enterprise equipment schema, common persistence model, or uniform context deployment is prescribed.

## Related Artifacts

- [Language and contexts](../docs/Authoritative/Canon/DomainModeling/language-and-contexts.md)
- [Booking map](component-contract-map.md)
- [Work example](domain-work-lifecycle.md)
