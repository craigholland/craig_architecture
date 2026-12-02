---
id: craig-architecture-domain-work-example
title: Inspection Work and Output Lifecycle
summary: Demonstrates accepted work, specialized data, assignments, revisions, guards,
  and distinct communication outcomes.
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
- work
- transitions
related:
- ../docs/Authoritative/Canon/DomainModeling/work-and-events.md
- ../docs/Authoritative/Canon/DomainModeling/invariants-and-aggregates.md
- domain-context-map.md
- ../templates/domain-model-decision.md
supersedes: []
---

# Inspection Work and Output Lifecycle

## Purpose

Show how work identity, specialized data, changing responsibility, and produced output can remain distinct in a small coherent domain.

## Scope

An illustrative equipment inspection service. The [work guide](../docs/Authoritative/Canon/DomainModeling/work-and-events.md) owns reusable guidance. States and policies below are local choices. This is a reasoned domain walkthrough, not operational inspection instructions or an executed application.

## Binding Decisions

### Concepts and ownership

| Concept | Owns | Boundary |
| --- | --- | --- |
| Intake request `I-12` | Proposed equipment reference and requested scope. | Can be declined without creating accepted work. |
| Work `W-31` | Accepted scope, equipment reference, lifecycle, and current assignment. | Work owner controls its transitions and accepted scope amendments. |
| Inspection detail | A supported variant: visual inspection with checklist version, or inventory verification with expected inventory version. | Creation validates fields for the chosen variant; unknown variants are rejected. |
| Assignment | Assignee, capacity, and effective start/end. | This example keeps assignment history within work's consistency boundary. |
| Report `R-6` | Content revisions, required sections, and submission/approval state. | Output owner controls content and revision status independently of work. |
| Notice attempt | Request/provider outcome for a communication attempt. | A best-effort effect; it does not determine work or report state. |

The requester asks for work; the equipment custodian benefits from the output; the assignee performs the work. They can coincide without merging their meanings. Domain participation does not by itself grant runtime authorization. This example assumes an authorized entry path whose policy is outside the walkthrough.

`InspectionDetail` can be a tagged variant composed into work. Separate work models or substitutable subtypes are alternatives if their behavior warrants them. A generic workflow framework is unnecessary for two known variants. Common fields describe stable shared meaning, not every possible future activity.

### Transition choices

| Operation | Guard and result | Rejection or separate meaning |
| --- | --- | --- |
| Accept intake | Supported variant, valid required data, agreed scope; create W-31 in `accepted`. | Declined or incomplete intake creates no accepted work. |
| Assign/reassign | Work is `accepted` or `active`; supplied assignee is eligible under project policy. Close previous assignment and establish the new one at supplied time. | Terminal work cannot be reassigned in this example. |
| Start | Work is `accepted` and has an eligible current assignment; move to `active`. | Missing assignment rejects start. |
| Complete | Work is `active`; the output owner reports a submitted report revision for the agreed scope; move to `completed`, recording the referenced revision. | Draft-only report rejects completion. Submission evidence is an observation, not a live cross-owner lock. |
| Cancel | Work is `accepted` or `active`; supplied reason; move to `cancelled`. | Completed work is not cancelled; a later engagement creates new work. |

These rules assume submitted report revisions remain addressable. Later report approval, correction, or supersession does not rewrite the completed work's evidence reference. A project requiring completion and output submission to commit atomically needs a suitable shared consistency contract; this example claims no such atomic guarantee.

The report's own required sections are `observations` and `next action`; these labels are local content rules. Submission rejects missing sections. Revision 2 can supersede revision 1 while preserving its addressability. Report approval is distinct from submission, work completion, repository approval, and notice delivery.

### Follow one change

I-12 is accepted as W-31 with a visual-inspection checklist version. Sam is assigned and work starts. Jo replaces Sam; the assignment history retains both periods. R-6 revision 1 is submitted. Completion records that revision and changes W-31 to `completed`. A later revision 2 corrects the report. The completed work still records which submitted revision supported its completion.

A `CompleteWork` command requests the operation and can be rejected. A `WorkCompleted` domain event describes an accepted occurrence under the chosen commit contract. A notice request is a separate effect. Here notice failure leaves completed work and the report intact; there is no durable delivery promise. Returning an event value from reasoning does not prove committed publication.

### Expected cases and proof boundaries

| Case | Expected result |
| --- | --- |
| Unknown detail variant | Reject construction; no generic payload fallback. |
| Reassignment during active work | Same work identity; old and new responsibility periods remain distinguishable. |
| Complete with only a draft | Reject; no completed event or success notice. |
| Submitted revision later superseded | Recorded completion evidence still points to the original revision. |
| Notice provider fails | Work remains completed; report state is unchanged. |
| Two competing completion writes | Actual storage contract must resolve the conflict; this prose does not prove it. |

## Constraints

Supplied time and eligibility evidence need explicit application boundaries. The example does not establish authority freshness, durable publication, isolation, or full reconstruction. Real implementation checks belong at those boundaries.

## Non-Goals

No universal work/role/report hierarchy, section schema, lifecycle, or message framework is prescribed.

## Related Artifacts

- [Work and events](../docs/Authoritative/Canon/DomainModeling/work-and-events.md)
- [Consistency boundaries](../docs/Authoritative/Canon/DomainModeling/invariants-and-aggregates.md)
- [Context map](domain-context-map.md)
- [Model decision aid](../templates/domain-model-decision.md)
