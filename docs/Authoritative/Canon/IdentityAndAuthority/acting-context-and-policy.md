---
id: craig-architecture-authority-acting-context-and-policy
title: Acting Context and Authorization Policy
summary: Explains decision inputs, policy ownership, enforcement, outcomes, obligations,
  and negative cases.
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
- identity
- authority
- core-guidance
related:
- ../../Identity/core-profile-obligations.md
- README.md
- resource-scope-and-relationships.md
- evidence-freshness-and-revocation.md
- ../../../../examples/contextual-resource-access.md
supersedes: []
---

# Acting Context and Authorization Policy

## Purpose

Make a permission decision understandable at the boundary where an operation takes effect.

## Scope

Use when actor context or evidence affects permission. The [core](../../Identity/core-profile-obligations.md) owns explicit authority, behavior/failures, and external capability boundaries. The project's governing policy selects its actual grants, denials, and uncertainty treatment.

## Binding Decisions

### Name the decision inputs and owner

| Concern | Relevant meaning |
| --- | --- |
| Principal and initiator | Who the boundary recognizes, and who requested the action if different. |
| Acting capacity | The context in which the actor seeks to act; eligibility/assignment/delegation basis if needed. |
| Operation and target | The requested action and identified resource, tenant, version, or bounded scope. |
| Evidence and policy | Resource relationships, accepted observations, effective/recorded time, applicable policy version, and relevant constraints. |
| Decision point | Where authorization is evaluated and enforced relative to commit, disclosure, dispatch, or external effect. |
| Outcome and obligations | Allowed, denied, unresolved/error, and conditions that must be satisfied before proceeding under this policy. |

Include only inputs that affect the decision. A requested role id, tenant id, or on-behalf-of value is not trusted evidence merely because a caller supplied it. Explain how the boundary accepts or rejects that acting context. A resource lookup establishes existence or a relationship only to the extent its contract says so.

The policy owner defines domain permission meaning. Application coordination obtains evidence through declared capabilities, invokes reasoning, and enforces the resulting conditions. Outer adapters perform provider-specific enforcement/translation. Decision and enforcement can share an implementation where appropriate, but their responsibilities remain inspectable.

### Choose a proportionate policy representation

Role-based rules group permissions by capacity. Attribute-based rules use relevant facts. Relationship-based rules traverse explicit relationships. Capability grants can encode a bounded delegated permission. A small function or table can suffice; a policy engine is optional. Define precedence, combination, scope, and conflict behavior for the rules actually used. Any-grant-wins and deny-overrides are different policies.

### Preserve outcome meaning

Denied means the policy rejected the operation on the available basis. Unresolved can mean required evidence is missing, stale, contradictory, unavailable, or unsupported. An exception or pending check is not an established authorization decision. A project can choose denial, deferral, or a separately justified fallback for a particular operation; the fallback needs an explicit policy basis rather than an accidental conversion to true.

Make obligations meaningful: an allow conditioned on a target version, approval, quota, or audit prerequisite is not unconditional. Explain where the condition is enforced. A disabled button or earlier check does not alone protect another entry path or a later changed target.

### Verify positive and negative paths

Trace one allowed operation, a wrong-capacity/target rejection, missing/stale evidence, and unavailable policy input as applicable. Inspect direct, batch, administrative, deferred, and retry paths that can reach the same effect. A mock decision does not prove a real endpoint enforces it. The [access example](../../../../examples/contextual-resource-access.md) provides a complete local policy and expected outcomes.

## Constraints

Keep a change in policy meaning within its owner's approval boundary. A role registry, ORM decorator, cache, prompt, or service credential is a mechanism, not a complete authorization explanation.

## Non-Goals

No universal rule-combination algorithm, controller, policy language, Boolean interface, fail-closed profile, or requirement for a separate policy service is selected.

## Related Artifacts

- [Authority route](README.md)
- [Resource scope](resource-scope-and-relationships.md)
- [Freshness and revocation](evidence-freshness-and-revocation.md)
- [Worked access case](../../../../examples/contextual-resource-access.md)
