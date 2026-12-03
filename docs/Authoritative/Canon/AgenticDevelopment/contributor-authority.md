---
id: craig-architecture-contributor-authority
title: Contributor Assignment and Delegation Authority
summary: Owns the boundary between accountable agent assignments, delegated execution,
  workflow handoff, and capabilities.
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
- agentic-development
- authority
- core-guidance
related:
- ../../Identity/core-profile-obligations.md
- ../../Identity/approval-and-deviation-policy.md
- ../RepoManagement/operation-authority.md
- ../IdentityAndAuthority/authority-boundaries.md
- README.md
supersedes: []
---

# Contributor Assignment and Delegation Authority

## Purpose

Keep an AI contributor's assigned work, accountability, and decision authority inspectable and proportionate.

## Scope

The contributor-authority boundary under the approved [core](../../Identity/core-profile-obligations.md) and [approval policy](../../Identity/approval-and-deviation-policy.md). This is the scoped authority owner. The [agentic task routes](README.md) supply the portable model, selectable catalogs, workflow/protocol definitions, and supporting examples without adding authority.

## Binding Decisions

An assignment identifies the outcome, scope, acceptance expectations, applicable constraints, and authority to act. A role describes accountability; a runtime instance executes work. A skill/tool supplies capability. A mode describes execution context. None alone grants a broader assignment or reserved approval authority.

Where delegation is authorized, identify its bounded work, permitted operations, inherited constraints, expected return, and escalation path. The accountable contributor remains accountable for the assembled result unless an eligible handoff explicitly changes ownership under the applicable governance. Delegation of a subtask does not implicitly delegate standards approval, publication, or unrelated mutation.

Use a concise inspectable record appropriate to the work. A structured form can improve resumption and validation; it need not be a mandatory runtime schema. Preserve existing authorization rather than asking again for routine compatible work. If a new decision is required, make it concrete and route it to the eligible owner; independent approved work can continue.

At handoff, distinguish work completed, actual verification, unresolved findings, and decisions still needed. A delegate's report is evidence for assessment, not proof that all acceptance conditions or approval gates passed. An actor reviewing its own work does not become an independent reviewer by changing its role label.

The [repository operation owner](../RepoManagement/operation-authority.md) governs what consequential repository action is being attempted. The [standards approval policy](../../Identity/approval-and-deviation-policy.md) governs changes to architectural meaning. Product runtime permission uses [identity/authority guidance](../IdentityAndAuthority/README.md).

## Constraints

Apply the current assignment and actual host/project instructions. This guide does not request delegation where it is unavailable or unauthorized, appoint a reviewer, or turn an unresolved question into implied approval. Additional shared workflow prescriptions require their own adoption.

## Non-Goals

No parent/specialist class hierarchy, fixed agent roster, universal protocol contract, autonomous publication right, or orchestration runtime is prescribed.

## Related Artifacts

- [Core](../../Identity/core-profile-obligations.md)
- [Approval policy](../../Identity/approval-and-deviation-policy.md)
- [Cross-discipline boundaries](../IdentityAndAuthority/authority-boundaries.md)
- [Repository operations](../RepoManagement/operation-authority.md)
