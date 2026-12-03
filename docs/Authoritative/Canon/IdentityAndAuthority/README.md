---
id: craig-architecture-identity-authority-navigation
title: Identity, Contextual Authority, and Accountability
summary: Routes identity, acting context, resource scope, evidence, delegation, attribution,
  and operation-authority decisions.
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
- identity
- authority
- navigation
related:
- ../../Identity/core-profile-obligations.md
- ../../Identity/approval-and-deviation-policy.md
- ../AgenticDevelopment/contributor-authority.md
- ../RepoManagement/operation-authority.md
- ../../../../templates/authority-decision.md
- ../../../../templates/accountability-evidence.md
supersedes: []
---

# Identity, Contextual Authority, and Accountability

## Purpose

Help a project explain who acts, in what capacity, over which resources, under which authority, and with what accountable evidence.

## Scope

Use these language-independent routes when an operation might be allowed for one actor, capacity, target or evidence state and refused for another. The approved [core obligations](../../Identity/core-profile-obligations.md) and [approval policy](../../Identity/approval-and-deviation-policy.md) retain requirement and approval ownership. An identity hierarchy or policy engine is not required.

## Binding Decisions

### Read for the actual decision

| Concern | Short route | Useful result |
| --- | --- | --- |
| Resolve an actor, session, or external account | [Identity and authentication](identity-and-authentication.md). | Separate enduring identity, authentication evidence, and product authority. |
| Decide whether an operation is permitted | [Acting context and policy](acting-context-and-policy.md), affected owner contract. | Explicit actor, capacity, operation, resource, evidence, and result meaning. |
| Scope a grant or relationship-based rule | [Resources and relationships](resource-scope-and-relationships.md), [worked access case](../../../../examples/contextual-resource-access.md). | Preserve target/tenant/action distinctions and contextual eligibility. |
| Use cached, missing, stale, or revoked evidence | [Freshness and revocation](evidence-freshness-and-revocation.md), [queued-work case](../../../../examples/authority-change-during-work.md). | Declare the decision point, uncertainty, and in-flight action policy. |
| Act for someone else or use a privileged service | [Delegation and privileged operations](delegation-and-privileged-operations.md). | Bound authority, attribution, duration, and return/escalation. |
| Explain a consequential action later | [Attribution and accountability](attribution-and-accountability.md). | Distinguish initiator, executor, decision basis, attempted action, and confirmed result. |
| Cross product, agent, or repository authority | [Authority boundaries](authority-boundaries.md), [contributor authority](../AgenticDevelopment/contributor-authority.md), [repository operations](../RepoManagement/operation-authority.md). | Find the governing owner without deriving permission from capability. |

Use the [authority-decision aid](../../../../templates/authority-decision.md) for unresolved consequential choices and the [evidence aid](../../../../templates/accountability-evidence.md) where later explanation matters. A concise section in an existing binding can suffice. Read only the relevant route and actual project contracts; creating a record for every trivial action is unnecessary.

### Start with one allowed and one rejected operation

Identify the actor and trusted evidence boundary. Distinguish requested acting context from accepted capacity. Name the resource/operation and policy owner. State relevant freshness, relationship, delegation, failure, and attribution semantics. Verify the actual enforcement path and reconcile affected contracts.

In the [private-report example](../../../../examples/contextual-resource-access.md#expected-alternative-cases), the same authenticated actor can be allowed to read one report as a maintainer and denied a report in another organization. Stale evidence can instead leave that example's decision unresolved. Start at the link for what changed: [target scope](resource-scope-and-relationships.md#bind-meaning-to-a-target), [evidence freshness](evidence-freshness-and-revocation.md#choose-the-decision-boundary), or [accountability](attribution-and-accountability.md#record-the-distinctions-the-claim-needs). The example's local freshness limit is not a shared policy.

The core already requires explicit consequential authority, bounded work, understandable behavior, relevant participation/history semantics, and meaningful verification. Further shared requirements about universal fail-closed behavior, live revalidation, audit durability, or one delegation representation need their own approval; example policies do not adopt them globally.

## Constraints

Role names, account links, possession of credentials, document status, tool availability, and passing checks do not manufacture authority. A project may choose stronger local constraints through its governance. Examples state their own policies and proof limits.

## Non-Goals

No mandatory provider, role roster, controller, policy engine, identity proofing level, credential technology, or universal current-authority guarantee is selected.

## Related Artifacts

- [Core obligations](../../Identity/core-profile-obligations.md)
- [Approval policy](../../Identity/approval-and-deviation-policy.md)
- [Domain participation](../DomainModeling/participants-and-relationships.md)
- [All task routes](../../../README.md)
