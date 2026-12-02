---
id: craig-architecture-authority-delegation-and-privileged-operations
title: Delegation and Privileged Operations
summary: Explains bounded acting-for authority, service identities, intervention,
  handoff, and accountability.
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
- ../../Identity/approval-and-deviation-policy.md
- ../AgenticDevelopment/contributor-authority.md
- ../RepoManagement/operation-authority.md
- ../../../../examples/delegated-revision-approval.md
supersedes: []
---

# Delegation and Privileged Operations

## Purpose

Keep delegated execution and privileged operation scope explicit without turning a role name into unrestricted authority.

## Scope

Use when an actor performs work for another actor or an application has administrative/system operations. The [core](../../Identity/core-profile-obligations.md) owns consequential authority and bounded work; the [approval policy](../../Identity/approval-and-deviation-policy.md) owns standards delegation and reserved decisions.

## Binding Decisions

### Describe the actual delegation

Distinguish initiator, delegating authority, delegate/executor, beneficiary, acting capacity, permitted operations/targets, time/conditions, expected result, and limits where they affect meaning. A delegation can be a concise assignment or a durable grant according to its use. It does not establish broader authority than the governing basis permits.

Define whether subdelegation is allowed, what ends or revokes the assignment, and who receives results or unresolved questions. Delegating execution does not by itself transfer policy ownership, standards approval, or overall accountability. A separate authorized handoff can transfer workflow ownership under its governing contract; an execution-mode change or capability lookup does not do so automatically.

### Identify privileged actors and purposes

A background service can be the accountable principal for its own bounded operation. Where it executes a user's request, preserve that initiator and the relevant authority basis rather than replacing the explanation with a generic system label. Possessing a service credential or running inside a trusted process is capability evidence, not a complete policy for every resource.

Describe any bypass, disabled check, repair path, or emergency intervention as a chosen scoped operation with its governing owner, prerequisites, evidence, limits, and completion/failure meaning. An administrative role is not automatically permission to redefine product policy or standards. Test-only/harness behavior needs an explicit environment boundary if its use could otherwise be mistaken for real authority.

### Keep return and escalation useful

Report the bounded result, actual changed state, relevant evidence, incomplete obligations, and any needed decision. Escalation returns a question to an eligible authority; it does not silently widen scope. Existing authorization remains usable within its limits, so routine compatible work does not need repeated approval merely because it is delegated or performed by an agent.

The [contributor owner](../AgenticDevelopment/contributor-authority.md) governs agent assignments. The [repository operation owner](../RepoManagement/operation-authority.md) distinguishes review, mutation, merge, and publication. Product delegation does not grant those unrelated permissions.

## Constraints

Conditional checks, exception paths, nested contexts, and concurrent work need actual verification where they can change the acting principal or bypass enforcement. A thread-local controller or name such as System is not proof that attribution, scope, restoration, or revocation is correct.

## Non-Goals

No universal RoleAssignment/ExecutionBinding class, mandatory agent roster, standing system bypass, emergency procedure, or token technology is prescribed.

## Related Artifacts

- [Authority route](README.md)
- [Contributor authority](../AgenticDevelopment/contributor-authority.md)
- [Repository operations](../RepoManagement/operation-authority.md)
- [Delegated revision example](../../../../examples/delegated-revision-approval.md)
