---
id: craig-architecture-docs-authoritative-canon-planning-readme
title: Grounded Planning Decision Routes
summary: Routes objectives through discovery, architecture assessment, executable
  work, and assembled handoff.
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
- ../../Identity/core-profile-obligations.md
- ../../Identity/approval-and-deviation-policy.md
- ../Ontology/Documentation-Ontology.md
- ../../../../examples/grounded-capability-change.md
- ../Verification/README.md
- ../CI/README.md
supersedes: []
---

# Grounded Planning Decision Routes

## Purpose

Help an agent turn intent into a coherent change that another contributor can execute and assess without hidden context.

## Scope

Practical explanation of bounded work, ownership, deliberate evolution, local contracts, and meaningful verification under the approved core. The [core](../../Identity/core-profile-obligations.md) owns minimum obligations; this guide adds no universal planning schema or work hierarchy.

## Binding Decisions

### Pick the current action

| Task | Short route | Usable result |
| --- | --- | --- |
| Understand or qualify a new objective | [Intent/readiness](intent-and-readiness.md), relevant owner/contract | Scope and acceptance, authority, open questions, and the smallest useful next step. |
| Find what actually owns the behavior | [Grounded discovery](grounded-discovery.md), [assessment](architecture-assessment.md) | Relevant inspected surfaces, findings, confidence, and reuse/change direction. |
| Split or sequence a larger change | [Decomposition](decomposition-and-sequencing.md), [shape review](code-shape-and-hotspots.md) | Dependency-aware work with coherent boundaries and an integration owner. |
| Give a worker an assignment or start it | [Task contract/intake](task-contracts-and-intake.md), actual project authority/contract | Executable scope, relevant technical guidance, checks, and a return target. |
| Finish a task or combine child work | [Assembled review/handoff](assembled-review-and-handoff.md), [agent transitions](../AgenticDevelopment/delegation-handoff-and-escalation.md) | Truthful result and evidence, explicit gaps, and a known next responsibility. |

### Use only enough planning

For an already authorized small change, inspect its owner, actual affected implementation and applicable checks; confirm outcome/constraints; make the coherent change; reconcile contracts; verify and return. A concise existing task note can carry that work. Do not create release scaffolding or seek the same authorization again to satisfy a guide's table.

For larger or uncertain work, separate discovery findings, decisions, proposed execution, and approval. The [intake aid](../../../../templates/change-intake.md), [discovery aid](../../../../templates/architecture-discovery.md), and [task aid](../../../../templates/bounded-task-plan.md) help where reconstruction would otherwise be difficult. They are optional content aids, not new ontology templates or mandatory machine packets.

The [worked capability change](../../../../examples/grounded-capability-change.md) supplies a baseline, objective, inspected surfaces, a resolved question, architecture choices, sequenced tasks, acceptance cases, and an assembled handoff. All project assumptions and illustrative outcomes are defined locally.

For actual check/review selection and evidence, use [verification routes](../Verification/README.md) and [CI routes](../CI/README.md).

### Preserve rule ownership

[Architecture](../Architecture/README.md) owns dependency and composition meaning. [Local contracts](../Architecture/LocalContracts/README.md) own scoped discovery/reconciliation. [Contributor authority](../AgenticDevelopment/contributor-authority.md) owns assignment, delegation, and responsibility transfer; [capacity](../AgenticDevelopment/capacity-and-coordination.md) distinguishes assumptions from availability. Planning connects these owners to actual work instead of restating their rules in a competing policy.

Use the ontology's `planning` class for a proposed execution plan, `reviews` for findings/evidence, and `authoritative` for actual governing decisions within their approved scope. Status, ticket labels, folder names, and the existence of a scaffold are not approval.

## Constraints

Apply actual assignment and project governance. Planning records do not override requirements owners or grant consequential operations. Preserve existing authorization for routine compatible work; unresolved decisions hold their dependent work.

## Non-Goals

No required project-management tool, fixed artifact ladder, agent roster, branch scheme, or runtime framework.

## Related Artifacts

- [Core](../../Identity/core-profile-obligations.md)
- [Approval owner](../../Identity/approval-and-deviation-policy.md)
- [Ontology](../Ontology/Documentation-Ontology.md)
- [Worked change](../../../../examples/grounded-capability-change.md)
