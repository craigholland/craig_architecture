---
id: craig-architecture-repository-operation-authority
title: Repository Operation Authority
summary: Owns distinctions among repository principals, operations, targets, review,
  approval, and publication authority.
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
- repo-management
- authority
- core-guidance
related:
- ../../Identity/core-profile-obligations.md
- ../../Identity/approval-and-deviation-policy.md
- ../AgenticDevelopment/contributor-authority.md
- ../IdentityAndAuthority/authority-boundaries.md
- ../../../../examples/delegated-revision-approval.md
- README.md
supersedes: []
---

# Repository Operation Authority

## Purpose

Keep repository operations bound to actual principals, targets, conditions, and authorization.

## Scope

The repository-operation boundary under the [core](../../Identity/core-profile-obligations.md) and [approval policy](../../Identity/approval-and-deviation-policy.md). The [operation routes](README.md) supply focused principal/target/audit/maintenance explanations; adopting projects select their provider and concrete controls.

## Binding Decisions

Identify the operation, target, acting principal, applicable authorization, and conditions. Read access, local editing, commenting/review publication, pushing, merging, tagging/releasing, changing automation, and administration are distinct operation families. One grant can cover a bounded set; it does not imply unrelated operations or targets.

Content approval and execution authority are separate. Review findings support a decision; the eligible approver supplies actual approval within scope. A later revision can invalidate relevant earlier review. Publication follows the separately granted authority for that revision/operation. In this standards repository, the approved policy defines Craig's reserved decisions and Codex's scoped authoring/local-commit assignment; publication is authorized separately.

Provider credentials and permissions determine what an implementation can enforce, while the governing assignment defines what it may do. Explain how actual provider controls support important boundaries where available and what limitations remain. Prompt text or a role label alone is not evidence that a provider prevented an unauthorized operation. This guide supplies no new provider control or credential policy.

For accountability, distinguish the stable visible principal from a transient worker/session. Preserve the initiating/approving actor and relevant operation/target/revision basis where the project's explanation needs it. Commit author metadata alone need not identify the credential principal that pushed or the authority that approved publication. Keep actual execution results distinct from an intended operation or successful local check.

Use existing compatible authorization without repetitive requests. When a requested next action exceeds it, prepare the concrete reviewed result and identify the missing decision under its owner. The [delegated revision example](../../../../examples/delegated-revision-approval.md) shows why a review of one revision and a push of another operation need explicit scope.

## Constraints

This document explains the boundary; it does not grant merge/release rights, prescribe a branch ladder, configure provider enforcement, or appoint an independent reviewer. New shared operation-control requirements need their governing decision.

## Non-Goals

No universal bot identity, provider scope name, credential duration, branch protection, or release workflow is selected.

## Related Artifacts

- [Approval policy](../../Identity/approval-and-deviation-policy.md)
- [Contributor authority](../AgenticDevelopment/contributor-authority.md)
- [Cross-discipline boundaries](../IdentityAndAuthority/authority-boundaries.md)
- [Revision example](../../../../examples/delegated-revision-approval.md)
