---
id: craig-architecture-docs-authoritative-canon-planning-assembled-review-and-handoff
title: Assembled Task Review and Handoff
summary: Explains whole-scope acceptance, periphery, evidence freshness, contract
  reconciliation, and usable return.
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
- ../AgenticDevelopment/contributor-authority.md
- ../Architecture/LocalContracts/reconciliation-and-authority.md
- ../../../../templates/agent-work-record.md
- ../../../../examples/grounded-capability-change.md
supersedes: []
---

# Assembled Task Review and Handoff

## Purpose

Make the assembled task understandable at its next boundary rather than rely on the last slice or a stack of local pass reports.

## Scope

Practical explanation of bounded work, ownership, deliberate evolution, local contracts, and meaningful verification under the approved core. The [core](../../Identity/core-profile-obligations.md) owns minimum obligations; this guide adds no universal planning schema or work hierarchy.

## Binding Decisions

### Assess the whole intended result

Compare the delivered outcome with task and parent acceptance, including meaningful negative/failure paths. Inventory the complete change and the immediate periphery needed to understand its behavior: callers, public contracts, state, adapter/composition, configuration, generated inputs/outputs, relevant tests, and user-facing flow. Keep the inspection bounded to relevant evidence; a task review need not audit every unrelated subsystem.

If several slices or children contributed, check their actual assembled compatibility. A service test and a UI test can both pass while request omission, error translation, state refresh, or API shape is inconsistent. Inspect the end-to-end contract and exercise appropriate integration cases; do not concatenate reports and declare the parent accepted.

### Tie claims to the checked state

Record what ran, relevant setup/environment, scope and input/revision state, actual result, and failures/skips/blocks. Distinguish source inspection, test execution, rendered observation, and review. Plan a runnable check by locating its actual project definition and prerequisites; an invented command string in a task is not proof that verification exists.

If the reviewed/handed-off state changes, classify the delta. Source, tests, configuration, contracts, generated output, or governing requirements can invalidate different parts of prior evidence. Refresh affected checks and assessment. A documentation/evidence-only change also needs inspection; do not assume either universal harmlessness or a universal full rerun. Exact CI packet, digest/final-head, and hosted check formats belong to their selected verification binding.

### Reconcile contracts as current truth

Use the [local-contract procedure](../Architecture/LocalContracts/reconciliation-and-authority.md). Review affected responsibilities, dependencies, public surfaces, file index, cross-folder assumptions, gaps, checks, and evidence. Revise facts where needed, preserve invariants, and leave accurate sections unchanged with a truthful reviewed conclusion. Known gaps hold unresolved limitations, not a task changelog. Date edits do not prove reconciliation.

### Return usable state

Supply completed and remaining scope; relevant artifacts/current state; acceptance trace; actual verification/review and limits; unresolved findings/decisions; applicable contract reconciliation; intended recipient and next action. Use the existing [work/return aid](../../../../templates/agent-work-record.md) when helpful. A partial return is valid evidence, not a completed acceptance gate.

The accountable contributor owns integration unless an eligible explicit handoff changes responsibility. Preparing/sending a handoff does not prove intake accepted. Author checks remain self-verification; independent review needs its actual eligible assignment and execution. Review readiness, review acceptance, merge execution, and publication are distinct.

Proceed to subsequent work when the existing assignment and sequencing authorize it. If the workflow actually requires an unresolved review or integration dependency, hold that dependent path and state the needed decision. A project may select bounded wait/observation behavior; a universal polling service or mandatory human pause after every task is not required by this guide.

## Constraints

Apply actual assignment and project governance. Planning records do not override requirements owners or grant consequential operations. Preserve existing authorization for routine compatible work; unresolved decisions hold their dependent work.

## Non-Goals

No required project-management tool, fixed artifact ladder, agent roster, branch scheme, or runtime framework.

## Related Artifacts

- [Core evidence owner](../../Identity/core-profile-obligations.md)
- [Assignment/handoff owner](../AgenticDevelopment/contributor-authority.md)
- [Contract reconciliation](../Architecture/LocalContracts/reconciliation-and-authority.md)
- [Return aid](../../../../templates/agent-work-record.md)
- [Worked change](../../../../examples/grounded-capability-change.md)
