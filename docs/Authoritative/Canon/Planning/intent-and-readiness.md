---
id: craig-architecture-docs-authoritative-canon-planning-intent-and-readiness
title: Intent, Readiness, and Planning Decisions
summary: Explains scope qualification, explicit questions, proportionate planning,
  and usable readiness outcomes.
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
- ../../Identity/approval-and-deviation-policy.md
- ../AgenticDevelopment/contributor-authority.md
- grounded-discovery.md
- ../../../../templates/change-intake.md
supersedes: []
---

# Intent, Readiness, and Planning Decisions

## Purpose

Make the desired outcome and authority concrete before turning uncertainty into a queue of implementation work.

## Scope

Practical explanation of bounded work, ownership, deliberate evolution, local contracts, and meaningful verification under the approved core. The [core](../../Identity/core-profile-obligations.md) owns minimum obligations; this guide adds no universal planning schema or work hierarchy.

## Binding Decisions

### Establish the objective

Identify the user/operator outcome, relevant governing requirements, included behavior, non-goals, acceptance expectations, constraints, accountable owner, and actual authorization. Distinguish a requested outcome from a proposed implementation. “Add a new service” may be one option; discover whether an existing owner already supplies the capability before adopting that design.

An exploratory discussion can inform a plan without approving its unresolved choices. A plan can be explicitly approved while some independent work remains bounded by a later decision. Identify what is settled and what is not; do not reopen covered routine choices or treat a general agreement as disposition of every Review Question.

### Choose an honest readiness outcome

| Finding | Useful next action |
| --- | --- |
| Outcome and next scope are sufficient | Proceed with the authorized next level of planning or execution; preserve the applicable decision boundary. |
| A consequential behavior or ownership question is unclear | Present the concrete question, inspected evidence/options, recommendation and impact to the eligible decision owner. Hold dependent action. |
| Work is small | Use a direct bounded assignment instead of manufacturing a release/epic/story ladder. |
| Work mixes unrelated outcomes or cannot be reviewed coherently | Propose narrower outcomes or an accountable parent split with explicit dependencies. |
| Relevant architecture or proof expectations are missing | Perform scoped discovery or obtain the missing input before assigning speculative implementation. |
| An outcome is deferred or outside authorization | Preserve the known gap and its owner/trigger. A backlog entry is not standing permission. |

These are explanatory outcomes, not required status enums. A project's automated planning workflow may bind them to typed states. Such a binding needs explicit semantics; a “ready” label alone does not establish them.

### Resolve questions without stopping unrelated work

For a material question, record the actual choice needed, affected behavior/surfaces, eligible decision-maker, alternatives and recommendation, consequences, and dependent scope. Identify the answer or explicit bounded delegation when it arrives. If no answer exists, keep the question unresolved. Silence, elapsed time, a completed child plan, and a passing linter are not substitutes.

Continue independent authorized discovery or implementation where the answer cannot invalidate it. If the uncertainty changes the whole outcome or safe boundary, narrow work to useful evidence gathering until resolved. Make the proposed result concrete enough to review before asking for a final consequential decision.

### Separate planning readiness from delivery readiness

A worker-ready plan can still require execution authorization, an unavailable environment, later independent review, or a reserved publication action. State these separately. A release scaffold can organize intended work and evidence without proving decomposition complete, runtime viability, or readiness to ship. Use an existing concise note when it supplies the same meaning.

## Constraints

Apply actual assignment and project governance. Planning records do not override requirements owners or grant consequential operations. Preserve existing authorization for routine compatible work; unresolved decisions hold their dependent work.

## Non-Goals

No required project-management tool, fixed artifact ladder, agent roster, branch scheme, or runtime framework.

## Related Artifacts

- [Approval policy](../../Identity/approval-and-deviation-policy.md)
- [Assignment authority](../AgenticDevelopment/contributor-authority.md)
- [Discovery](grounded-discovery.md)
- [Intake aid](../../../../templates/change-intake.md)
