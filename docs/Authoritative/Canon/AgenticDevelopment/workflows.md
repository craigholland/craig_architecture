---
id: craig-architecture-docs-authoritative-canon-agenticdevelopment-workflows
title: Workflow Composition and Recipe Patterns
summary: Explains portable workflow steps, loops, exits, and project binding with
  concrete selectable recipe families.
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
- core-guidance
related:
- protocols.md
- ../../../../templates/agent-workflow.md
- capacity-and-coordination.md
- bindings-and-materialization.md
supersedes: []
---

# Workflow Composition and Recipe Patterns

## Purpose

Compose repeatable work without burying protocol meaning or authority inside runtime prompts.

## Scope

Portable recipes. The adopting project selects actual actors, artifact surfaces, required gates, and authority. The [protocol definitions](protocols.md) own action meaning; the [assignment owner](contributor-authority.md) owns permission.

## Binding Decisions

### Describe a recipe proportionately

A useful recipe identifies intent and entry, actor slots and responsibility affinities, required inputs, abstract artifacts, ordered protocol steps, dependencies/conditions/loops, evidence, exits, and next intake. The [recipe aid](../../../../templates/agent-workflow.md) supports Markdown or an explicitly selected machine representation.

Slots such as producer, reviewer, planner, recovery owner, and delivery operator describe work; they do not appoint separate people or processes. Artifact kinds such as assignment, change surface, verification record, findings, and return bind to actual notes/files/records/provider surfaces downstream. Avoid encoding branch names or privileges into portable steps.

For loops, name the collection, readiness/dependency condition, action, result, return target, and termination. A rework loop needs a reassessed state or explicit block; “repeat until accepted” is incomplete without scope and authority. Resume from actual known state; waiting or retrying does not create an accepted handoff or permission.

### Selectable recipe families

| Recipe | Portable path | Explicit project choices |
| --- | --- | --- |
| Grounded planning | Approved intent → actual owner/surface discovery → bounded dependency-aware plan → resolve material questions → execution intake. | Planning depth, artifact levels, decision gates, actual capacity. |
| Bounded worker delivery | Valid assignment → inspect contracts/current state → plan only needed slices → execute/check → reconcile → return. | Whether slices or review gates are needed; evidence surfaces; actual publication operations. |
| Backend capability change | Worker path with domain/API/state boundaries and assembled behavior verification. | Language, storage, integration surface, and applicable consistency guarantees. |
| Code review and rework | Valid review intake → inspect changed behavior/negative paths/tests → findings/outcome → bounded rework → reassess changed state. | Independent reviewer assignment, review scope, severity/disposition policy. |
| Architecture review | Assembled scope → trace boundaries/dependencies/contracts/call paths → structural findings and evolution implications → rework or next intake. | Aggregation level and whether this is a required gate. |
| Security review | Trust/operation scope → actual authority and input/effect paths → findings/evidence gaps → eligible risk decision or rework. | Security reviewer/decision owner and required specialist checks. |
| Product/experience review | Intended outcomes → actual flows and rendered/operational evidence → acceptance gaps → corrective work or next intake. | Scenarios, supported states/platforms, user acceptance and accessibility depth. |
| Release readiness | Reconcile product/architecture/security/verification outcomes and remaining risks → readiness recommendation → eligible release decision. | Release definition, required gates, branch/provider binding, publication authority. |
| Coordination/gate observation | Assigned scope → observe actual progress/evidence → route missing inputs/blocks → report readiness or perform separately authorized progression. | Coordinator identity, observation source, heartbeat/wait policy, allowed operations. Coordination is not QA or Owner approval. |

These families preserve broad development concerns without requiring release/epic/story/task hierarchies or a coordinator service. Detailed planning and verification obligations keep their own scope; choosing a family does not silently activate a larger gate system.

### Complete simple composition

The [single-contributor case](../../../../examples/single-contributor-workflow.md) binds producer/planner/self-check responsibilities to one actor and returns to the task owner. The [delegation case](../../../../examples/bounded-delegation-and-return.md) adds two bounded outputs, dependency-aware assembly, partial return, escalation, and rework. Neither needs a runtime workflow engine.

## Constraints

If a project adopts a machine schema, parsing and reference checks must be separated from semantic and live execution evidence. A valid document alone does not prove a workflow ran or gates were satisfied.

## Non-Goals

No mandatory YAML format, fixed gate matrix, worker wait daemon, branch recipe, or delivery action permission.

## Related Artifacts

- [Protocols](protocols.md)
- [Recipe aid](../../../../templates/agent-workflow.md)
- [Capacity](capacity-and-coordination.md)
- [Runtime boundary](bindings-and-materialization.md)
