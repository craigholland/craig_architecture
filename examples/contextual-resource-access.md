---
id: craig-architecture-contextual-access-example
title: Contextual Report Access
summary: Demonstrates a complete local policy with permitted, wrong-scope, missing,
  stale, and unavailable-evidence cases.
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
- identity
- authority
related:
- ../docs/Authoritative/Canon/IdentityAndAuthority/acting-context-and-policy.md
- ../docs/Authoritative/Canon/IdentityAndAuthority/resource-scope-and-relationships.md
- authority-change-during-work.md
supersedes: []
---

# Contextual Report Access

## Purpose

Show how identity evidence, acting capacity, resource relationships, and freshness combine into one bounded access decision.

## Scope

An illustrative maintenance service with private inspection reports. Policies below apply only here. The [authority guides](../docs/Authoritative/Canon/IdentityAndAuthority/README.md) own reusable explanations. These are reasoned acceptance cases, not an executed authentication service or endpoint.

## Binding Decisions

### Local identity and policy

Account A-9 resolves to actor P-17 under an accepted session S-4. A provider link E-2 establishes only the account-control claim accepted by this service; it is not a report grant. Display-name or email similarity never performs automatic account merging in this example. An ambiguous link is held for explicit account recovery.

Report R-6 belongs to organization O-4 and accepted work W-31. The requester selects capacity maintainer in O-4. Membership M-12 identifies P-17 in that capacity. Grant G-12 permits P-17, in that capacity, to read R-6 in O-4. Neither membership alone nor the linked account grants unrelated operations or reports.

The service's selected `ReadPrivateReport` policy requires:

1. An accepted principal/account resolution and capacity bound to that actor.
2. An active membership for the resource's organization at the supplied decision instant.
3. An accepted, unrevoked, unexpired grant covering that actor, capacity, operation, and exact report/organization.
4. Required grant evidence observed no more than two minutes before evaluation, with no future observation time. This is an example-specific freshness limit.

An absent, expired, or incompatible basis denies the operation. Stale, contradictory, or unavailable required evidence yields an unresolved decision and returns no protected content; the caller can refresh or retry through the allowed route. These are local choices, not a universal failure policy.

### Positive trace

All instants below are UTC on 2027-01-25. At 10:04, P-17 asks to read R-6 as O-4 maintainer. M-12 is effective then. G-12 covers the requested operation/target, was observed at 10:03, and has effective interval `[10:00, 10:10)`. The policy accepts that evidence, the application enforces the decision before returning the protected report, and its evidence record identifies the actor/context, target, G-12 version, policy version, and decision time.

This policy permits the bounded-age observation at evaluation. It makes no claim that the remote grant source is locked against later changes. A project needing a stronger action-time guarantee must choose and verify a capable boundary.

### Expected alternative cases

| Input change | Decision and effect |
| --- | --- |
| Only S-4 and E-2 exist; no G-12 | Denied; no protected content returned. |
| Selected capacity belongs to P-99 | Denied; caller-supplied capacity does not establish acting-for authority. |
| Target belongs to O-7 | Denied; O-4 scope does not extend to a sibling organization. |
| Same evidence requests approve/publish rather than read | Denied; read does not confer those operations. |
| G-12 observation is 10:00 at evaluation 10:04 | Unresolved stale evidence; refresh before allowing. |
| G-12 is revoked or the decision is at its excluded expiry instant 10:10 | Denied under this policy. |
| Provider lookup times out or the resource relationship cannot be resolved | Unresolved; no implicit grant or system-principal fallback. |
| Target or actor is substituted on a batch/direct entry path | Apply the same relevant policy; do not rely solely on UI filtering. |

### Evidence and enforcement checks

An implementation would exercise accepted/rejected cases at the actual delivery/application boundary, including alternate entry paths and data-return behavior. Pure decision cases do not prove an endpoint protects content. User-facing errors follow this example's generic denial/unavailability classes; they do not reveal another account's evidence or a private target's existence. Restricted diagnostic evidence can retain the policy reason under its access rules.

## Constraints

No protocol, token validation, provider call, cache invalidation, race prevention, or audit persistence has been executed. The report's public pseudonym can differ from internal attribution; this example grants no public disclosure or repository authority.

## Non-Goals

No mandatory grant record, two-minute TTL, provider, role hierarchy, or global fail-closed profile is adopted.

## Related Artifacts

- [Policy meaning](../docs/Authoritative/Canon/IdentityAndAuthority/acting-context-and-policy.md)
- [Resource scope](../docs/Authoritative/Canon/IdentityAndAuthority/resource-scope-and-relationships.md)
- [Authority change case](authority-change-during-work.md)
