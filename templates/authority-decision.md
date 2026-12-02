---
id: craig-architecture-authority-decision-aid
title: Authority Decision Aid
summary: Offers a concise way to explain applicable actors, policy, scope, evidence,
  uncertainty, and enforcement.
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
- authority
- authoring-aid
related:
- ../docs/Authoritative/Canon/IdentityAndAuthority/README.md
- accountability-evidence.md
- state-boundary-decision.md
supersedes: []
---

# Authority Decision Aid

## Purpose

Make a consequential permission or acting-context choice reviewable without requiring a policy engine or document per operation.

## Scope

A content aid for [identity/authority guidance](../docs/Authoritative/Canon/IdentityAndAuthority/README.md). Use the project's ontology and existing owning document where practical. This is not a native template, new metadata axis, or universal grant schema.

## Binding Decisions

Start with one allowed operation and one rejection. Link established rules instead of copying their requirements. Add only relevant concerns:

| Concern | Record |
| --- | --- |
| Owner and action | Policy owner, operation, resource/tenant/version, authoritative facts, and actual effect boundary. |
| Actor/context | Principal, initiator, selected capacity, beneficiary/delegate, and how the context is accepted. |
| Evidence | Source/method, identity/relationship/grant meaning, applicable versions/times, and trust limits. |
| Policy/result | Relevant rules and combination, allow/deny/unresolved meaning, conditions, and enforcement. |
| Change/uncertainty | Freshness/reuse, revocation, missing/provider-failure behavior, in-flight work, and retries. |
| Privilege | Any delegated/system/repair path, limits, return/escalation, and distinct authority basis. |
| Accountability | Evidence needed to explain the decision/effect; retention/access and known gaps. |
| Verification/governance | Actual positive/negative checks, boundary evidence, review/approval scope, and unresolved decisions. |

A simple project can use a few paragraphs and existing contracts. An absent concern needs no placeholder framework. Where a needed choice is unresolved, record the gap and bound dependent work; do not invent an implicit grant to make the flow proceed.

## Constraints

This aid documents decisions; it does not grant authority or prove an endpoint enforces policy. Distinguish proposed checks, author verification, independent review, standards approval, and operation execution.

## Non-Goals

No universal role hierarchy, compulsory per-request artifact, policy engine, or new approval ceremony is introduced.

## Related Artifacts

- [Authority routes](../docs/Authoritative/Canon/IdentityAndAuthority/README.md)
- [Evidence aid](accountability-evidence.md)
- [State decision aid](state-boundary-decision.md)
