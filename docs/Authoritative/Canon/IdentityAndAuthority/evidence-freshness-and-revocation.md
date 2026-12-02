---
id: craig-architecture-authority-evidence-freshness-and-revocation
title: Evidence Freshness, Revocation, and Decision Time
summary: Distinguishes evidence age, validity, invalidation, in-flight work, and actual
  enforcement guarantees.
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
- ../Persistence/temporal-storage-and-correction.md
- ../../../../examples/authority-change-during-work.md
supersedes: []
---

# Evidence Freshness, Revocation, and Decision Time

## Purpose

Make decisions based on changing authority understandable over time, including when evidence cannot be refreshed.

## Scope

Use when permissions or supporting evidence can change before an operation takes effect. This explains the [core](../../Identity/core-profile-obligations.md) obligations for explicit authority, relevant history, external inputs, failures, and consistency. Actual freshness and revocation policies remain project choices unless an adopted requirement specifies them.

## Binding Decisions

### Distinguish the times and versions

Evidence observation time says when a source was checked. Effective time says when a grant or relationship applies. Recorded time says when a version became known locally. Decision time and action time can differ. A recent local read can return old external evidence; a still-authenticated session can outlive a resource grant.

Define the operation's acceptable evidence age/version, trust source, expiry/open-period meaning, invalidation signals, and behavior when fresh evidence is unavailable. A cached result needs a scope and reuse contract if decisions rely on it. Include actor/capacity, operation, resource/tenant, relevant versions, and constraints in cache semantics as needed; a key missing a consequential dimension can reuse the wrong decision.

### Choose the decision boundary

Some policies permit a bounded-age observation. Others require re-evaluation before commit, dispatch, disclosure, or another consequential effect. Choose the boundary from the domain's needs. Live revalidation still observes a point in time; it does not automatically lock a provider's future permission changes.

If the promise is that a grant cannot change between decision and a local commit, the actual implementation needs a shared version/fence, transaction, or other capable boundary. State limits when the authority source and effect cannot share that guarantee. A unit test of a policy function does not prove the absence of that race.

### Define change effects explicitly

Revoked, expired, stale, rejected, missing, and unknown are different evidence states. Choose their consequences for new work, already accepted work, queued effects, retries, historical records, and previously disclosed data. Revoking a future-use grant does not erase past external disclosure. Corrected knowledge does not automatically invalidate a past decision without a governing policy.

For long-running work, state which decision can be reused and which action requires a new one. A resumed task or retry can have a different target version, actor context, or grant. Retry identity and authorization identity solve different problems. Reusing an operation receipt is not permission for a new effect beyond its recorded scope.

### Make uncertainty actionable

An unavailable authority provider can produce an unresolved result instead of proof of a grant or proof of revocation. The owning policy selects denial, deferral, bounded reuse, or a separately authorized recovery path for that operation. Make the resulting limits visible to callers and accountable owners. A missing user or resource must not be silently interpreted as system authority.

## Constraints

No TTL, global revalidation rule, or automatic revocation consequence follows just from an evidence timestamp. Verify missing/stale/future/revoked states and changes between decision and effect against the actual boundary promised. The [queued-work example](../../../../examples/authority-change-during-work.md) chooses a concrete local policy.

## Non-Goals

No universal current-authority guarantee, cache implementation, immediate global revocation, or mandatory historical replay is adopted.

## Related Artifacts

- [Authority route](README.md)
- [Temporal storage](../Persistence/temporal-storage-and-correction.md)
- [Queued-work example](../../../../examples/authority-change-during-work.md)
