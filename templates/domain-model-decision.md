---
id: craig-architecture-domain-model-decision-aid
title: Domain Model Decision Aid
summary: Provides a concise way to record applicable modeling choices, invariants,
  alternatives, and evidence.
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
- authoring-aid
related:
- ../docs/Authoritative/Canon/DomainModeling/README.md
- component-contract-map.md
- local-contract.md
supersedes: []
---

# Domain Model Decision Aid

## Purpose

Help a project record a consequential modeling decision without manufacturing a model for every possible concern.

## Scope

A content aid for the [domain-modeling guidance](../docs/Authoritative/Canon/DomainModeling/README.md). Use the project's ontology and owning document. This aid is not a native ontology template, extra document class, or mandatory per-entity artifact.

## Binding Decisions

### Smallest useful record

Start with the concept, its owning context, one accepted operation, and one rejection. Link existing decisions instead of copying their requirements. Add only applicable rows:

| Concern | Record |
| --- | --- |
| Vocabulary/owner | Meaning here, authoritative facts/rules, public consumers, and translation from other meanings. |
| Continuity/value | What remains the same through change; identifier scope; equality, units, precision, unknowns. |
| Participation/association | Participant, capacity, endpoints, eligibility, cardinality, attributes, and lifecycle that matter. |
| Time/provenance | Effective versus recorded/observed time, boundaries, corrections, preservation, and source/version meaning. |
| Behavior/consistency | Invariants, construction, guards, failures, consistency boundary, competing-write behavior, and uncertainty. |
| Output/effects | Separate work/output lifecycles, authoritative/derived representations, and the actual state/message promise. |
| Representation | Chosen records/functions/types/modules and why; a simpler alternative considered; known limitations. |
| Verification/authority | Relevant checks and their input state; unproved guarantees; owning approval/deviation route for new meaning. |

An absent concern needs no placeholder implementation. If absence is not obvious, one sentence explaining applicability can be sufficient. An unresolved consequential choice remains a visible gap with bounded dependent work.

### Review the assembled meaning

Trace the accepted and rejected cases through boundary translation, domain decision, state ownership, and effects. Include a temporal or concurrency case only when the claim depends on it. Reconcile nearby contracts and consumer assumptions. Record actual verification separately from proposed checks and independent review.

## Constraints

Use existing owners and proportionate detail. Completing a table does not prove a guarantee or approve a new standard. This aid does not replace the project's authoritative decisions or runnable checks.

## Non-Goals

No universal schema, model inventory, approval ceremony per class, or extra ontology axis is introduced.

## Related Artifacts

- [Domain routes](../docs/Authoritative/Canon/DomainModeling/README.md)
- [Component map aid](component-contract-map.md)
- [Local contract aid](local-contract.md)
