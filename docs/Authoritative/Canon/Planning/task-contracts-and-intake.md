---
id: craig-architecture-docs-authoritative-canon-planning-task-contracts-and-intake
title: Worker-Ready Task Contracts and Intake
summary: Explains concrete bounded assignments, initial intake, lighter current-state
  checks, and safe correction of stale plans.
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
- planning
- core-guidance
related:
- ../AgenticDevelopment/contributor-authority.md
- architecture-assessment.md
- ../../../../templates/bounded-task-plan.md
- assembled-review-and-handoff.md
- ../Architecture/LocalContracts/reconciliation-and-authority.md
supersedes: []
---

# Worker-Ready Task Contracts and Intake

## Purpose

Let a worker begin and finish useful work without reconstructing scope, architectural direction, or verification from hidden context.

## Scope

Practical explanation of bounded work, ownership, deliberate evolution, local contracts, and meaningful verification under the approved core. The [core](../../Identity/core-profile-obligations.md) owns minimum obligations; this guide adds no universal planning schema or work hierarchy.

## Binding Decisions

### A usable assignment

The [contributor-authority owner](../AgenticDevelopment/contributor-authority.md) defines assignment and delegation authority. Apply that meaning in a concise project task, issue, note, or packet. The following concerns make it executable:

| Concern | Useful content |
| --- | --- |
| Outcome and basis | Intended result, authoritative requirements/actual approval, parent scope where applicable. |
| Scope and responsibility | Accountable/executing owner, expected changed/new surface family, non-goals, preserved neighboring behavior, permitted consequential operations. |
| Grounding and direction | Relevant assessment, reuse/modification/extension targets, justified new seams, prohibited duplication, dependency/composition constraints. |
| Acceptance | Observable allowed, rejected, failure, and invariant cases appropriate to the changed behavior. |
| Prerequisites and sequence | Actual base/state, dependencies and readiness, overlap/shared-edit handling, relevant environment/capability. |
| Verification | Applicable actual checks and context/prerequisites; assembled proof and review expectations; known omissions. |
| Local contracts | Relevant contract chain and sections likely to need reconciliation or reviewed-unchanged conclusions. |
| Handoff and decisions | Integration/review recipient, next action, unresolved questions, stop conditions, and deferred scope. |

Use the [task aid](../../../../templates/bounded-task-plan.md) when useful. Branches, PR targets, evidence paths, runtime assets, and wait policy are supplied only when the chosen project workflow uses them. No field name here grants an operation or requires an otherwise absent artifact family.

### Intake once; check material changes at each start

For a new assignment package, understand the outcome, governing owners/contracts, actual implementation/configuration/test surfaces, dependency/target state, acceptance, permitted actions, evidence, and next recipient. Inspect the actual task and relevant current artifacts; do not implement from an outdated copied prompt alone.

For the next covered task, perform a lighter start check: is it still authorized and next in sequence, are prerequisites present, did the owner/contract/target or parallel activity change, and are checks/return conditions still clear? Reuse sufficient findings instead of mechanically repeating an entire intake. Resume after interruption by reconciling recorded state with actual files and known decisions.

Infer routine compatible details where the assignment and evidence make them clear. If missing information would change behavior, architecture, safety, or authority, present the exact gap and hold the dependent action. A worker can propose a corrected split or collect relevant evidence; it cannot convert an unapproved scope expansion into permission by rewriting its own packet.

### Execute within scope and return actual state

Select the smallest useful internal slices when needed; the worker need not recreate upstream product planning. Run relevant checks as behavior changes, reconcile affected contract sections, assess the assembled task, and return completed/partial/blocked scope with actual evidence and the requested next action. Current authorization covers compatible routine work. Rework responds to findings; an unresolved broader decision remains with its eligible owner.

Before a separately authorized repository action, inspect the relevant current target/delta and preserve assigned scope through the project's integration mechanism. A planning guide does not universally prescribe branch refresh, rebasing, merging, review requests, or publication. [Repository operation authority](../RepoManagement/operation-authority.md) owns those permissions.

## Constraints

Apply actual assignment and project governance. Planning records do not override requirements owners or grant consequential operations. Preserve existing authorization for routine compatible work; unresolved decisions hold their dependent work.

## Non-Goals

No required project-management tool, fixed artifact ladder, agent roster, branch scheme, or runtime framework.

## Related Artifacts

- [Authority owner](../AgenticDevelopment/contributor-authority.md)
- [Assessment](architecture-assessment.md)
- [Task aid](../../../../templates/bounded-task-plan.md)
- [Handoff](assembled-review-and-handoff.md)
- [Contract reconciliation](../Architecture/LocalContracts/reconciliation-and-authority.md)
