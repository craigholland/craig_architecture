---
id: craig-architecture-docs-authoritative-canon-planning-architecture-assessment
title: Architecture Assessment for Planned Change
summary: Explains planning resolution, rule implications, reuse choices, new seams,
  and actionable technical guidance.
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
- planning
- core-guidance
related:
- ../Architecture/boundaries-and-composition.md
- ../Architecture/components-and-contracts.md
- grounded-discovery.md
- decomposition-and-sequencing.md
- ../../../../templates/architecture-discovery.md
supersedes: []
---

# Architecture Assessment for Planned Change

## Purpose

Translate discovered truth into bounded technical direction while preserving implementation judgment.

## Scope

Use this when deciding whether to reuse, reshape or replace an existing capability. Compare options against the needed outcome, actual owners and inspected dependencies. The [core](../../Identity/core-profile-obligations.md) remains the requirement owner.

## Binding Decisions

### Connect governing rules to the proposed work

Identify the applicable architectural requirements and their implications for this objective. Listing a document title alone is insufficient. For example, inward dependencies imply that an application use case consumes the owned repository interface and the outer adapter supplies persistence; they do not imply that every change needs a new interface or layer.

At outcome/milestone scale, identify users, coherent capabilities, major boundaries, integration risk, evidence, and deferred scope. At capability/module scale, identify existing components, contracts, consumers, state, cross-boundary behavior, and dependencies. Near execution, identify concrete surface families or existing symbols, preserved contracts, relevant tests/configuration, and a bounded next change. Increase detail as decisions become executable; do not pretend a high-level scaffold is a complete task inventory.

### Choose the change at its existing owner

| Choice | Evidence and guidance to supply |
| --- | --- |
| Reuse | Existing behavior already satisfies the requirement; name its contract and intended consumer. |
| Modify | Existing owner remains correct; identify the behavior/surface that changes and what must remain true. |
| Extend | An existing seam supports new behavior or a new implementation; explain substitution/translation and composition. |
| Introduce a new owner or seam | Explain why existing surfaces are absent, overloaded, wrongly placed, or would create unacceptable coupling; name the bounded responsibility and consumer. |
| Leave unchanged | Name relevant periphery or state that must be preserved and why no mutation is planned. |

State prohibited duplication where it is a plausible implementation trap: another eligibility service, independent status cache, copied schema, parallel workflow, or hand-edited generated projection. This protects ownership; it does not prohibit useful new concepts or deliberate refactoring under the assignment.

### Give guidance just short of implementation

Name intended surfaces, public behavior, relevant invariants, allowed dependencies, translation/composition direction, new-object rationale, evidence, integration owner, and stop/decision conditions. Reference an exact existing method or schema when it is the contract to reuse. Describe a proposed new public contract concretely when needed for independent contributions to agree. Leave private helper names, class decomposition, and local coding choices to the worker unless a real requirement or existing boundary constrains them.

A plan can be too vague (“implement cancellation”) or prematurely specific (inventing every private helper without inspecting current code). Give enough technical direction to constrain the outcome and prevent duplicate architecture. If an earlier assumption proves false, update the assessment and dependent tasks rather than force the obsolete implementation sketch.

### Keep assessment and authority distinct

An assessment records inspected surfaces, findings, alternatives, confidence, risks, and decisions needed. A new architecture decision needs its actual owner. A planner assessing its own plan is author analysis; the label “architecture assessor” does not establish independent review. Structured fields or an assessment registry may help automation, but concise prose with traceable meaning remains valid for the core.

## Constraints

Hold only decisions whose owner, current behavior or material dependency is still unknown. Record the evidence gap instead of inferring authority or replacing the actual requirement owner.

## Non-Goals

A short assessment can suffice; no scorecard or prescribed decomposition follows.

## Related Artifacts

- [Architecture boundaries](../Architecture/boundaries-and-composition.md)
- [Components/contracts](../Architecture/components-and-contracts.md)
- [Discovery](grounded-discovery.md)
- [Decomposition](decomposition-and-sequencing.md)
- [Discovery aid](../../../../templates/architecture-discovery.md)
