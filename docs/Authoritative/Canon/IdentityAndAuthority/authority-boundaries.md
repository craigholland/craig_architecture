---
id: craig-architecture-authority-authority-boundaries
title: Product, Contributor, Repository, and Standards Authority
summary: Assigns distinct owners to authority concerns and prevents evidence or capability
  from crossing scopes implicitly.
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
- ../AgenticDevelopment/contributor-authority.md
- ../RepoManagement/operation-authority.md
- ../../Identity/approval-and-deviation-policy.md
supersedes: []
---

# Product, Contributor, Repository, and Standards Authority

## Purpose

Route each consequential decision to the governing owner without conflating similarly named roles or providers.

## Scope

Cross-discipline explanation of the approved [core](../../Identity/core-profile-obligations.md) and [approval policy](../../Identity/approval-and-deviation-policy.md). It does not grant authority or fill in unadopted workflow/provider policies.

## Binding Decisions

### Choose the correct owner

| Concern | Owner and local explanation | Important distinction |
| --- | --- | --- |
| Domain participation | [Domain model](../DomainModeling/participants-and-relationships.md) and the adopting project's concept owner. | A capacity or relationship can matter to behavior without granting every operation. |
| Product authentication/access | [Identity and policy](acting-context-and-policy.md), with project bindings. | Account/session/link evidence and resource permission are distinct. |
| Agent assignment/delegation | [Contributor authority](../AgenticDevelopment/contributor-authority.md). | A skill, mode, specialist label, or tool does not expand the assignment. |
| Repository operation | [Operation authority](../RepoManagement/operation-authority.md), with project/provider bindings. | Review, local editing, publication, merge, tagging, and workflow changes can have different authorization. |
| Shared standards meaning | [Approval policy](../../Identity/approval-and-deviation-policy.md). | Craig retains reserved decisions; discussion and checks do not adopt a standard. |
| Downstream project choice/deviation | Project owner within the [adopted approval/deviation policy](../../Identity/approval-and-deviation-policy.md). | Permitted choices, stronger local constraints, departures, and unmet core obligations have different meanings. |

The same human or service can participate in several scopes. Each operation still uses its actual basis. An application account named reviewer is not automatically an independent code reviewer. Product approval of a report is not repository merge approval. A user authorizing one push does not automatically authorize every later publication.

### Follow the chain without inventing ceremony

Find existing authorization and project bindings first. Continue routine work within established scope; identify a genuinely missing decision when scope, target, policy, or consequence changes. Prepare concrete reviewable outputs before seeking the final approval needed for a consequential next action.

For standards changes, apply the already adopted approval policy: distinguish meaning-preserving maintenance from new normative guidance, identify compatible delegation, and keep reserved decisions with their owner. Local contracts refine an inherited rule's scope but cannot grant themselves authority to weaken it.

The two linked discipline owners supply the currently authored boundary guidance. Their wider agent-workflow, provider-principal, branch, credential, merge, and release catalogs are not implied to be complete. Project-specific permissions remain explicit rather than assumed from future documentation.

## Constraints

Dates, document class/status, credential possession, repository access, and successful automation are not independent evidence that a decision-maker authorized an operation. Preserve the revision/scope of actual review and approval when later changes can invalidate them.

## Non-Goals

No universal workflow roster, protected-branch layout, provider permission map, independent-review appointment, or publication delegation is created.

## Related Artifacts

- [Authority route](README.md)
- [Contributor owner](../AgenticDevelopment/contributor-authority.md)
- [Repository operation owner](../RepoManagement/operation-authority.md)
- [Approval policy](../../Identity/approval-and-deviation-policy.md)
