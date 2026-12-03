---
id: craig-architecture-templates-agent-workflow
title: Agent Workflow Definition Aid
summary: Supports portable recipe composition and explicit downstream binding.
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
- authoring-aid
related:
- ../docs/Authoritative/Canon/AgenticDevelopment/workflows.md
- ../docs/Authoritative/Canon/AgenticDevelopment/protocols.md
- ../examples/single-contributor-workflow.md
supersedes: []
---

# Agent Workflow Definition Aid

## Purpose

Help write a bounded, usable record without creating an extra approval process.

## Scope

Optional content aid under the selected guide revision. This is not a native ontology template or a required machine schema. If made into a project document, use its applicable ontology class and content template.

## Binding Decisions

### Recipe

- Intent, applicability, entry/preconditions, and expected exit states: …
- Actor slots and accountabilities, without assuming live appointments: …
- Required inputs, abstract artifact kinds, governing protocol references: …

| Step | Actor slot | Protocol | Required state/input | Output / next condition |
| --- | --- | --- | --- | --- |
| … | … | … | … | … |

Name dependency order; for each loop name collection/condition, returned state, reassessment, and termination/block path. Identify handoff/intake, rework, escalation, and recovery where applicable. State actual evidence expectations and unexamined concerns.

### Project binding

Map slots to eligible assigned actors, artifact kinds to actual surfaces, required versus optional gates, permitted operations/approval owners, selected capacity assumptions, and discovery route. State whether the record is prose or a separately governed machine schema. Validate actual syntax/references when a machine representation is selected, and distinguish those checks from execution/semantic review.

### Completion

Identify which outcomes are completion, acceptance for a specific review scope, partial/blocked, or an unresolved decision. Name the receiving responsibility and what remains with the current owner. A portable recipe does not choose branch names, prescribe release actions, or turn readiness into publication approval.

## Constraints

Use actual assignments, artifacts, checks, and authority. Omit irrelevant fields or combine them when meaning remains inspectable. Placeholders and example observations are not evidence.

## Non-Goals

No automatic execution, delegation, transmission, approval, or publication authority.

## Related Artifacts

- [Workflow model](../docs/Authoritative/Canon/AgenticDevelopment/workflows.md)
- [Protocol definitions](../docs/Authoritative/Canon/AgenticDevelopment/protocols.md)
- [Sequential example](../examples/single-contributor-workflow.md)
