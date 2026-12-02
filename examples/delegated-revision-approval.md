---
id: craig-architecture-delegated-approval-example
title: Delegated Work and Revision-Bound Approval
summary: Distinguishes delegated implementation, independent review, standards approval,
  local commits, and one authorized push.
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
- approval
- accountability
related:
- ../docs/Authoritative/Canon/IdentityAndAuthority/authority-boundaries.md
- ../docs/Authoritative/Canon/AgenticDevelopment/contributor-authority.md
- ../docs/Authoritative/Canon/RepoManagement/operation-authority.md
- ../docs/Authoritative/Identity/approval-and-deviation-policy.md
supersedes: []
---

# Delegated Work and Revision-Bound Approval

## Purpose

Show why actor accountability, review, approval, and operation execution need distinct scopes even when tools can perform them all.

## Scope

A fictional documentation project applying the [approved governance distinctions](../docs/Authoritative/Identity/approval-and-deviation-policy.md). Names and revision labels are illustrative. This case appoints no reviewer, grants no rights, and authorizes no action in the current repository.

## Binding Decisions

### Bounded assignment

Owner Mira authorizes contributor A to implement an agreed explanation, run checks, and create local commits. A can delegate a bounded link audit where the project's instructions permit it, retaining responsibility for the assembled result. The delegate returns findings and inspected revision R1; it receives no merge, publication, or standards-approval authority.

A uses stable contributor principal P-A in the project record and runtime U-7 for this execution. Those identify different things. A tool credential capable of pushing is not the Owner's publication decision. A product account also named reviewer supplies no repository review authority by itself.

### Review and decision

An actually assigned independent reviewer Pat assesses R1 within a stated technical scope. Mira approves the relevant content at R1 with no unresolved questions in that scope. A then makes a meaningful change at R2 that widens a permitted operation. The earlier assessment/approval cannot be represented as approving that changed meaning; A routes the affected change through the governing decision path.

This is different from routine work already covered by a compatible assignment or explicit standing delegation. Such work proceeds without repetitive permission requests. The distinction is scope and effect, not the number of files or size of the edit.

### Authorize a concrete operation

After the relevant review/decision, Mira explicitly authorizes pushing approved R2 to the project's named remote/branch. A executes that push and verifies the remote revision. This supplies publication authority for that operation; it does not imply a release tag, merge, automation change, or every later push.

| Situation | Correct interpretation |
| --- | --- |
| Delegate finishes a link audit | Evidence for A's assessment; no transfer of overall accountability or publication authority. |
| A switches its own role label to reviewer | Still author verification; no independent review created. |
| Tests pass at R1 | Evidence for checked R1 behavior/structure; no standards adoption or permission to push. |
| Mira approves R1, then meaning changes at R2 | Reassess affected review/approval; do not claim R2 was approved. |
| R2 push is authorized and remote matches | That operation is observed complete; later release/merge actions retain their own scope. |
| New local R3 is prepared afterward | The earlier push authorization does not by itself publish R3. |

### Evidence limits

The record identifies actor/executor, assignment, reviewer/approver, operation/target, actual revision, result, and unproved boundaries. Commit authorship alone does not identify the credential principal executing publication. An implementation would inspect actual assignment/review/approval records and provider receipts; this walkthrough performs no Git action or host-control test.

## Constraints

Apply existing actual authorization first. Do not invent an additional approval gate for compatible routine work or infer approval from a conversation that leaves material questions unresolved. The project and standards approval owners remain distinct where their decisions differ.

## Non-Goals

No branch ladder, mandatory agent roster, provider credential model, reviewer appointment, or new publication delegation is introduced.

## Related Artifacts

- [Authority boundaries](../docs/Authoritative/Canon/IdentityAndAuthority/authority-boundaries.md)
- [Contributor owner](../docs/Authoritative/Canon/AgenticDevelopment/contributor-authority.md)
- [Repository operation owner](../docs/Authoritative/Canon/RepoManagement/operation-authority.md)
