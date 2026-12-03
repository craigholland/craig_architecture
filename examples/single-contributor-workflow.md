---
id: craig-architecture-examples-single-contributor-workflow
title: One Contributor, Several Responsibilities
summary: Shows bounded delivery without compulsory agents, manifests, or workflow
  infrastructure.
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
- worked-example
related:
- ../docs/Authoritative/Canon/AgenticDevelopment/README.md
- ../docs/Authoritative/Canon/AgenticDevelopment/contributor-authority.md
- ../templates/agent-work-record.md
supersedes: []
---

# One Contributor, Several Responsibilities

## Purpose

Demonstrate portable guidance using a complete locally defined case.

## Scope

A small appointment application needs the empty-results message on its local availability screen corrected. The task owner authorizes one contributor to edit that screen, its behavior check, and affected explanation; deployment is outside the assignment. All outcomes below are illustrative reasoning, not an executed task, independent review, runtime trial, or real approval.

## Binding Decisions

### Concrete intake and binding

Outcome: when no appointment slots exist, the screen says “No slots available” and offers the existing refresh action. Existing loading, failure, and populated behavior must remain coherent. The local screen contract owns display/state mapping; the service contract owns availability truth. One actor performs planning, implementation, documentation, and self-check responsibilities. There is no delegation or independent review appointment. The project uses one Markdown task note, with links to changed surfaces and observed checks; it adopts no role files, capacity manifest, or runtime projections.

### Recipe and actions

| Step | Responsibility / protocol | Action and usable result |
| --- | --- | --- |
| Inspect | Planner / planning | Read the assignment, governing screen/service contracts, current branch/state, component, existing test, and actual check entry. Trace the empty response to the screen before editing. |
| Produce | Producer / execution | Reuse the current empty-state component; update text and preserve the refresh action. Adjust the behavior assertion only for the approved message. |
| Check | Producer self-check | Run the applicable behavior check and inspect/render empty, loading, failure, and populated states if the environment permits. Report actual results and limitations, rather than infer rendered quality from a source diff. |
| Reconcile | Producer / execution | Review the contract's affected sections. If behavior ownership and public rules remain accurate, record that conclusion without manufacturing a prose change. |
| Return | Producer / handoff | Identify changed artifacts/state, actual checks, open gaps, and requested task-owner acceptance. A completed local change does not deploy itself. |

### Optional feature PR delivery

If this project selects a feature PR and authorizes publication, use its verified integration base and inspect the actual working tree before branching. The narrow edit above can stay one change. For a larger feature, checkpoint coherent internal slices only when useful. You can open the one feature PR as a draft after the first coherent slice, if publication is already authorized. Label what is incomplete or unverified. Use the same PR for the assembled feature; before marking it ready for review, run the applicable assembled checks and report what ran against that exact head and what could not be checked.

For the same empty-state change, a review might find that a fetch error was treated as empty. Preserve the reported failure, add a case distinguishing failure from empty, repair the mapping, then refresh behavior and preview evidence affected by the new head. Send the revised head, finding disposition, actual checks, remaining gaps and requested integration action using the [work record](../templates/agent-work-record.md). The [worked review record](review-and-rework.md) shows how those observations can be assessed. The actor who opened the PR is not thereby an independent reviewer or authorized integrator.

### Illustrative return and exception

Suppose the behavior check passed but the local preview could not start. The return says: “Empty-state text and assertion updated; behavior check passed at the identified working state. Rendered layout/interaction remains unverified because preview startup failed. Loading/failure/populated source paths were inspected but not rendered. Please assess the remaining preview gap before accepting the task.” The actor does not invent a screenshot pass or call the self-check independent QA.

If the requested change instead removes server-side scheduling rules, the screen assignment does not cover that operation. Preserve the completed screen analysis, present the required service/domain decision to its eligible owner, and continue only independent covered work. If the current task owner accepts the bounded text change while scheduling policy remains unchanged, record that actual scope; do not infer acceptance from silence.

This path needs clear authority and truthful evidence, not a larger agent hierarchy. If preview starts and the states are actually checked later, update the return with those observed results and their state.

## Constraints

The example choices bind this case only. Apply the real project assignment, contracts, checks, and authority before taking actions.

## Non-Goals

No required roster, inheritance hierarchy, provider, schema, or runtime. No external message or publication action is authorized.

## Related Artifacts

- [Agent routes](../docs/Authoritative/Canon/AgenticDevelopment/README.md)
- [Authority owner](../docs/Authoritative/Canon/AgenticDevelopment/contributor-authority.md)
- [Work record aid](../templates/agent-work-record.md)
