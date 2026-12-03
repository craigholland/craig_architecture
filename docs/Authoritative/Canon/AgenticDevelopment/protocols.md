---
id: craig-architecture-docs-authoritative-canon-agenticdevelopment-protocols
title: Portable Protocol Definitions
summary: Defines action-family entry, work, outputs, and exceptional paths without
  a universal machine schema.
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
- contributor-authority.md
- delegation-handoff-and-escalation.md
- workflows.md
- ../../../../templates/agent-work-record.md
supersedes: []
---

# Portable Protocol Definitions

## Purpose

Give repeatable work explicit semantics so recipes can compose it without hiding decisions inside prompts.

## Scope

A portable action vocabulary and selectable protocol definitions. An assignment may use these concepts without adopting an orchestration framework. The [authority owner](contributor-authority.md) governs permitted actions.

## Binding Decisions

### Shared protocol concerns

Describe purpose/scope, actors, trigger/entry conditions, preconditions, allowed mutations, required inputs, expected outputs, exit criteria, next target, and escalation conditions. Keep these concerns inside the applicable ontology body template when authoring documentation; they need not be extra H2 sections or machine fields. Optional gate/pass context belongs only where relevant.

### Action families

| Protocol | Entry and inputs | Allowed work and expected return | Exit / exceptional path |
| --- | --- | --- | --- |
| Planning | Identifiable objective, governing inputs, known scope and constraints; execution needs shaping. | Inspect existing truth; clarify/decompose/sequence; return bounded work, dependencies, risks, decisions, and next owner. | A usable next assignment or explicit unresolved decision. Planning alone does not authorize deliverable mutation. |
| Execution | Authorized bounded assignment and owned surfaces, acceptance, constraints, and available prerequisites. | Produce the deliverable and supporting verification within scope; return changed artifacts, observed results, open items, and next action. | Bounded completion ready for declared intake, or explicit partial/blocked return. Completion is not self-acceptance at a separate gate. |
| Delegation | An authorized parent identifies useful bounded work and an eligible delegate. | Emit scoped intake, constraints, operations, return/evidence conditions, and escalation route. | Delegate can begin without guessing; parent retains accountability. Unclear scope/eligibility returns for clarification. |
| Handoff | Completed or clarified state, known recipient, and explicit next action. | Transfer usable context, evidence, open issues, and responsibility status. | Valid downstream intake; rejected/incomplete intake leaves ownership explicit. Blocked authority routes to escalation. |
| Review | Identified reviewed scope/state, relevant criteria and evidence, eligible reviewing assignment. | Inspect work, evaluate selected concerns, and return findings/outcome, coverage, proof limits, and next action. | Accepted for the stated review scope, changes required, needs clarification, blocked, or escalated. Review acceptance is not publication permission. |
| Rework | Findings/clarifications linked to prior delivered state and a known corrective owner. | Correct bounded surfaces or explain disposition; refresh evidence and link each response. | New handoff for reassessment, or explicit unresolved item. Broken ownership/contradictory state may require recovery. |
| Recovery | Ordinary progression is unsafe because ownership, inputs, or state are broken/ambiguous. | Preserve available work, diagnose, and restore valid assignment/contracts within authority. | Re-enter a named protocol with clarified owner/state, or escalate a concrete decision. Avoid unrelated creation during diagnosis. |
| Escalation | A decision/input/operation outside current authority is needed, with completed work identifiable. | Request eligible broader judgment using evidence/options/impact and held dependent work. | Decision or correctly routed unresolved request; no implied approval while waiting. Independent authorized work may continue. |

These are action meanings, not a required state machine or a mandatory sequence. A small bounded change may move directly through execution, self-check, and return under its assignment.

### Review passes are evaluation lenses

Code examines behavior and local implementation; architecture examines boundaries and assembled structure; security examines trust/authority and unsafe effects; product examines delivered user/operator outcomes and truthful guidance. Visual/UX or other specialized evaluation can be named when applicable. Select real scope and record unexamined concerns. A test runner and a reviewer perform different work; a role or mode label does not prove independence.

Gate-to-pass maps, severity scales, mandatory evidence/finalization schemas, workflow-level names, provider surfaces, and approval actions are adopting choices with their own owners. Reuse stable action meaning rather than inventing another protocol for every task level or review lens.

## Constraints

Concrete host/project instructions govern actual operation. Stronger shared schemas or gate policies are not activated by this definition table. Check actual criteria and state before progressing.

## Non-Goals

No mandatory protocol IDs/payloads, role roster, slice/branch ladder, or approval by status label.

## Related Artifacts

- [Authority](contributor-authority.md)
- [Boundary transitions](delegation-handoff-and-escalation.md)
- [Workflow composition](workflows.md)
- [Work record](../../../../templates/agent-work-record.md)
