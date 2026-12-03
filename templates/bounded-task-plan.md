---
id: craig-architecture-templates-bounded-task-plan
title: Bounded Task and Intake Aid
summary: Supports worker-ready scope, grounded technical guidance, dependencies, checks,
  and handoff.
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
- authoring-aid
related:
- ../docs/Authoritative/Canon/Planning/task-contracts-and-intake.md
- ../docs/Authoritative/Canon/Planning/assembled-review-and-handoff.md
- agent-work-record.md
supersedes: []
---

# Bounded Task and Intake Aid

## Purpose

Support concrete planning with an inspectable record that is only as large as the work needs.

## Scope

Optional content aid under the selected guide revision. This is not a native ontology template, universal schema, or additional approval process. A resulting project document uses its actual ontology class/template.

## Binding Decisions

### Assignment

- Outcome / parent scope / actual governing approval: …
- Accountable owner, executing actor, integration/review recipient: …
- Included behavior, expected new/changed surfaces, excluded scope: …
- Relevant discovery/assessment and existing owners to reuse, modify, or extend: …
- New seam/object rationale when needed; prohibited duplication/coupling: …
- Preserved invariants, public contracts, and permitted consequential operations: …

### Execution and proof

| Acceptance case | Expected behavior/state | Relevant check or review and prerequisites |
| --- | --- | --- |
| Allowed result | … | … |
| Rejected/negative path | … | … |
| Failure / invariant | … | … |

State dependency readiness and current base/state; sequence or explain needed internal slices; identify overlap/conflict handling and actual capacity assumptions if considering parallel work. Name affected local contracts and reconciliation expectations. Locate actual check definitions/commands and context; record unavailable evidence rather than inventing a runnable command.

### Start and return

Confirm current authorization, prerequisites, actual surfaces/contracts, checks, and recipient. State open questions, stop conditions, and which independent work can continue. At completion, supply actual changed state, acceptance trace, verification and limits, findings/dispositions, contract review, and next action using the existing return aid if useful. Include branch/PR targets, evidence paths, and wait behavior only when the project actually uses them.

## Constraints

Use actual sources, findings, authority, and checks. Omit inapplicable fields or combine concerns when their meaning remains clear. A placeholder is not evidence or approval.

## Non-Goals

No required release scaffold, work hierarchy, fixed field names, runtime assets, or publication action.

## Related Artifacts

- [Task/intake](../docs/Authoritative/Canon/Planning/task-contracts-and-intake.md)
- [Assembled handoff](../docs/Authoritative/Canon/Planning/assembled-review-and-handoff.md)
- [Return aid](agent-work-record.md)
