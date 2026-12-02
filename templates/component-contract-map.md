---
id: craig-architecture-component-map-aid
title: Component Contract Map Aid
summary: Provides a proportionate starting point for mapping component ownership, public contracts, and implementation
  evidence.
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
- components
- contracts
- authoring-aid
related:
- ../docs/Authoritative/Canon/Architecture/components-and-contracts.md
- ../examples/component-contract-map.md
- local-contract.md
supersedes: []
---

# Component Contract Map Aid

## Purpose

Help a project turn product intent into a small, inspectable ownership and contract map.

## Scope

An authoring aid for [components and contracts](../docs/Authoritative/Canon/Architecture/components-and-contracts.md). Use the project's ontology and actual concepts. This is guidance for content, not a new document class, metadata axis, or mandatory component schema.

## Binding Decisions

### Start with the smallest useful map

| Component | Owns | Public behavior | Consumes | Current realization | Contract/checks |
| --- | --- | --- | --- | --- | --- |
| Project-owned capability | Meaning, invariants, authoritative state. | Commands/queries and important results/failures. | Required public contracts or capabilities. | Actual code, delivery, storage, or view surfaces. | Local contract and meaningful checks. |

Add detail for consequential boundaries: input units and identifiers, freshness, side effects, authorization inputs, conflict behavior, state/message relationships, failure and recovery expectations. State unknowns explicitly rather than inventing guarantees.

### Review one flow

1. Choose an accepted operation and a rejected case.
2. Trace delivery translation, use-case coordination, domain decision, owned state, and external effects.
3. Label source dependencies separately from runtime calls.
4. Identify which boundary checks each result and which actual checks demonstrate it.
5. Record the scope of any fixture, provisional placement, or unresolved guarantee.

Keep the map current with ownership, public-surface, or cross-folder changes. A selective map is more useful than a mechanically exhaustive inventory with no stated meaning.

## Constraints

Deployments, packages, screens, and logical components are distinct views. Use explicit owners and actual consumers; do not create a component merely to fill a table. A map does not authorize a change in governing requirements.

## Non-Goals

This aid does not prescribe dot-object naming, a universal domain hierarchy, service extraction, database schemas, or a standard role roster.

## Related Artifacts

- [Component guidance](../docs/Authoritative/Canon/Architecture/components-and-contracts.md)
- [Worked map](../examples/component-contract-map.md)
- [Local contract aid](local-contract.md)
