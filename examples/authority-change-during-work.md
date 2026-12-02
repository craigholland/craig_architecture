---
id: craig-architecture-authority-change-example
title: Authority Changes During Queued Work
summary: Demonstrates acceptance versus later effect authorization, revocation, unavailable
  evidence, and attributable outcomes.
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
- authority
- accountability
related:
- ../docs/Authoritative/Canon/IdentityAndAuthority/evidence-freshness-and-revocation.md
- ../docs/Authoritative/Canon/IdentityAndAuthority/delegation-and-privileged-operations.md
- ../docs/Authoritative/Canon/Persistence/publication-and-retries.md
supersedes: []
---

# Authority Changes During Queued Work

## Purpose

Show a local policy for authority that changes after work is accepted but before a private report is sent.

## Scope

An illustrative report-delivery workflow. Its policy is independent of the read policy in [contextual access](contextual-resource-access.md). No worker, provider, transaction, or revocation test is implemented.

## Binding Decisions

### Accepted work and the consequential boundary

P-17 requests delivery of immutable report revision R-6/v2 to recipient C-8. Request D-5 records the initiator, content/recipient scope, and initial accepted basis. Queue acceptance does not promise permission for every later attempt. A bounded delivery service principal executes the work; it does not replace P-17's attribution or inherit unlimited report authority.

This example's product policy requires a new authorization for each dispatch attempt. The authority owner keeps a local publication grant G-31 and its revision. A capable local transaction checks the current grant, its effective/expiry state, the report/recipient scope, and the selected policy version; if allowed, it records the authorized attempt and evidence together. Missing required evidence, a denied grant, or failure to record this required evidence prevents creating an authorized attempt. Unavailable evidence defers the attempt.

The relevant local grant and target changes participate in that transaction/version boundary. A remote source can inform G-31 through a separate declared update contract; this example does not promise immediate observation of remote revocation. The local policy's decision point is authorization of the attempt, not proof that permission cannot change later during a provider call.

### Walk the changing cases

| State at the next attempt | Expected treatment |
| --- | --- |
| G-31 revision 7 is active and covers P-17, R-6/v2, C-8, and send | Record an authorized attempt with that exact basis, then request the provider effect under the bounded service authority. |
| G-31 is revoked at revision 8 before authorization | Deny the new attempt; preserve D-5 and the denial basis; do not send. |
| Target changes to R-6/v3 or recipient C-9 | Earlier scope does not cover it; resolve as a changed request under the governing policy. |
| Evidence cannot be resolved | Defer with an unresolved reason; no cached unconditional grant. |
| Recording required attempt evidence fails | No authorized attempt is committed under this example's atomic contract. |
| Grant changes after the attempt is authorized | The recorded decision remains attributable; this case promises no globally atomic check-and-provider-call or recall of already disclosed data. |

A worker may cancel an unsent attempt if it observes revocation before dispatch, but this does not prove the absence of a race between the last observation and the provider effect. A stronger no-effect-after-revocation promise needs a capable shared enforcement boundary and actual evidence; a recheck alone cannot manufacture it.

### Retry and accountability

The provider contract is assumed to accept a stable intent key with bounded duplicate-effect handling for the supported retention window. If it reports acceptance, record that milestone; it is not proof that a human received the report. A lost response leaves the effect outcome unknown. Use the provider's status/reconciliation contract instead of calling the timeout definite non-delivery.

A new send attempt still uses this example's current authorization policy. If the grant is now revoked, stop new sends. A separately authorized service operation can reconcile an earlier attempt's outcome without treating reconciliation as permission for a new disclosure. If provider status or deduplication cannot establish the needed answer, retain an unresolved outcome rather than inventing success.

Later correction of G-31 can change the current interpretation of earlier evidence. Reconsideration of the past action belongs to the policy owner; neither correction nor audit metadata can undo the external effect automatically.

## Constraints

The atomic local decision/evidence transaction and provider idempotency/status contracts are assumptions requiring actual integration/failure checks. Test revocation before authorization, target changes, audit-write failure, process restart, timeout after acceptance, retry after revocation, and the explicitly unprotected race. No global current-authority or delivery guarantee is proved here.

## Non-Goals

No mandatory outbox, live-provider check for every operation, immediate global revocation, or automatic retrospective invalidation is adopted.

## Related Artifacts

- [Freshness and revocation](../docs/Authoritative/Canon/IdentityAndAuthority/evidence-freshness-and-revocation.md)
- [Delegation and privilege](../docs/Authoritative/Canon/IdentityAndAuthority/delegation-and-privileged-operations.md)
- [Publication semantics](../docs/Authoritative/Canon/Persistence/publication-and-retries.md)
