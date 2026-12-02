---
id: craig-architecture-domain-work-and-events
title: Work, Specialization, Transitions, and Events
summary: Explains accepted work, variant data, assignment, outputs, transitions, commands,
  events, and communication.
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
- participants-and-relationships.md
- invariants-and-aggregates.md
supersedes: []
---

# Work, Specialization, Transitions, and Events

## Purpose

Keep the identity and progress of work distinct from its specialized data, produced artifacts, and outgoing communication.

## Scope

Use when a domain manages accepted work or consequential changes. The [core](../../Identity/core-profile-obligations.md) requires clear ownership, understandable transitions/failures, and explicit state/message relationships when reliable publication matters. A generic workflow engine is optional.

## Binding Decisions

### Identify the work and its neighboring concepts

Intake can represent a request before acceptance. Accepted work can have its own continuing identity, agreed scope, lifecycle, requester, beneficiary, and assignee. Distinguish those participants where their meanings differ; one person can occupy several positions without merging the concepts.

Specialized data describes what that work concerns. Composition, tagged variants, independent work models, or substitutable subtypes can all fit. Share only stable common meaning. Avoid both a universal base containing every subtype field and an unvalidated payload that hides domain rules.

An assignment can be a current reference, an association with history, or an independently identified relationship when its own lifecycle warrants it. A scope amendment can change agreed work while preserving identity; a new engagement can instead create new work. Those choices belong to the domain.

Produced output can have its own identity, revisions, content validity, review, and publication state. Finishing work, approving an output, exposing a projection, and delivering a notice are different facts. A single status field often obscures these distinctions. The [worked domain](../../../../examples/domain-work-lifecycle.md) demonstrates separate owners without requiring separate deployments.

### Explain transitions as behavior

For important operations, state the source state, inputs, guard, accepted result, rejection, evidence, and effects as needed. A transition table, functions, guarded methods, or a state machine can express the rules. Reassignment, cancellation, correction, reopening, and terminal states deserve explicit meaning when supported. A status enum alone does not enforce transitions.

Supply relevant time and acting context. Keep business guards distinct from repository approval, runtime authorization, and presentation visibility. When several changes form one invariant, use the chosen consistency boundary; do not infer it from one method call.

### Give commands, events, and messages precise meanings

| Concept | Meaning | Limit |
| --- | --- | --- |
| Command | A request to perform an operation. | It can be rejected; receipt does not prove completion. |
| Domain event | A meaningful occurrence stated in domain language. | Define when it becomes a committed fact and what identity/version it refers to. |
| Integration message | A communication across a declared boundary. | Translation and transport have their own failure, ordering, and duplication semantics. |
| Diagnostic/audit record | Evidence about execution or decisions. | A handler-completed log does not necessarily mean a business outcome or external delivery completed. |

Events can be returned as data from domain reasoning and coordinated by the application. A direct call can also express a small synchronous interaction. Event sourcing stores authoritative changes as events; CQRS separates command and query models. Neither follows automatically from using events or projections.

When publication reliability matters, define the relationship among accepted state, commit, publication intent, provider acceptance, and delivery. In-memory delay, a post-commit callback, a broker client flush, or an event name alone does not prove durable or exactly-once effects. Choose a mechanism and evidence meeting the actual promise; no universal outbox is selected here.

## Constraints

Keep vocabulary aligned across the work owner, output owner, authority owner, and communication capability. Imported product state names, fixed reviewer counts, and callback naming conventions are not general domain laws.

## Non-Goals

No universal Activity/Case hierarchy, shared status machine, durable broker, event-sourced store, or prescribed command framework is required.

## Related Artifacts

- [Domain route](README.md)
- [Behavior and state](../Architecture/behavior-and-state.md)
- [Work example](../../../../examples/domain-work-lifecycle.md)
