---
id: craig-architecture-authority-identity-and-authentication
title: Actor Identity and Authentication Evidence
summary: Distinguishes enduring actors, local accounts, external subjects, sessions,
  links, and authorization.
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
- acting-context-and-policy.md
- ../DomainModeling/identity-and-values.md
supersedes: []
---

# Actor Identity and Authentication Evidence

## Purpose

Keep identity continuity and accepted authentication evidence separate from authority over an operation.

## Scope

Use when resolving an actor, linking identities, or interpreting a session. The [core](../../Identity/core-profile-obligations.md) owns enduring identity, explicit authority, inward dependencies, and boundary translation. Protocol and provider mechanics belong in their project/technology bindings.

## Binding Decisions

### Distinguish the concepts that matter

An actor is an identified participant in an action; it can be a person, organization, service, or other domain concept. An account is a system's representation used for participation/access. A principal is the identity the relevant trust boundary recognizes for an operation. A session or runtime instance is a bounded execution context. These can correspond without being one universal object or class.

Authentication supplies evidence accepted under a defined trust policy for a principal or session. It does not by itself establish every real-world identity claim, professional qualification, resource relationship, or authorization. Describe what was actually established and its limits.

An external account link records an accepted relationship between a local account and a namespaced external subject. A profile name or email can change or collide. Decide identity resolution, linking, unlinking, recovery, duplicate handling, and merge consequences where supported. Do not silently convert ambiguous evidence into proof that two accounts are the same continuing actor.

### Preserve the boundary

Provider/transport adapters validate their bound authentication mechanism and translate its evidence into application vocabulary. Inner reasoning receives the facts/capabilities it needs rather than importing provider token objects, SDKs, or ambient session machinery. Composition chooses the implementation.

An evidence record can carry subject namespace, verification method, observation/version, lifecycle, and limitations where decisions need them. A label such as verified must state what it verifies: control of an account differs from accepted qualifications or current authority over a resource. Fixture evidence should remain distinguishable from provider observations when that distinction affects decisions.

### Keep neighboring decisions separate

A local account may start onboarding while lacking eligibility for assigned work. A successfully resumed session may still lack the requested acting capacity. Linking a professional profile may support vetting without granting approval. Public visibility of a resource can support an explicitly public read policy while proving no authority to modify, disclose, submit, or publish on its owner's behalf.

Changes to authentication state can affect future decisions under the chosen policy; they need not automatically change every domain relationship. State relevant invalidation/recovery behavior instead of treating all lifecycle states as interchangeable.

## Constraints

Raw credentials are evidence-bearing infrastructure material, not the domain meaning of an actor or grant. Specify needed evidence access, exposure, and retention under the responsible owner. This guide does not validate a provider protocol or select a production authentication configuration.

## Non-Goals

No common Account/Person base, automatic provider linking, email identity key, universal proofing level, session implementation, or mandatory external provider is prescribed.

## Related Artifacts

- [Authority route](README.md)
- [Acting context and policy](acting-context-and-policy.md)
- [Identity and values](../DomainModeling/identity-and-values.md)
