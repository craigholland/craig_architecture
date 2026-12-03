---
id: craig-architecture-docs-authoritative-canon-agenticdevelopment-delegation-handoff-and-escalation
title: Delegation, Return, Handoff, and Escalation
summary: Provides practical boundary transitions while keeping their authority with
  the contributor assignment owner.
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
- protocols.md
- ../../../../examples/bounded-delegation-and-return.md
- ../RepoManagement/operation-authority.md
supersedes: []
---

# Delegation, Return, Handoff, and Escalation

## Purpose

Move work between boundaries without losing partial work, accountability, or the decision still needed.

## Scope

Operational explanation of [contributor authority](contributor-authority.md). The mechanism and record format are project choices; authority and actual assignment remain governing.

## Binding Decisions

### Before delegating

Confirm delegation is available and authorized. Identify the bounded outcome and surfaces, allowed operations, inherited rules, required inputs, expected return/evidence, parent integration, and conditions for stopping or asking for a decision. Give the delegate enough context to avoid guessing while keeping unrelated material out of the packet. Use the [work record aid](../../../../templates/agent-work-record.md) if helpful.

The parent retains responsibility for assembled work. A delegate can decide compatible details within its scope; it does not need repeated permission for those details. Missing authority blocks the dependent operation, while independent authorized work can continue.

### Interpret returns and transitions

| Event | Sender supplies | Receiver/owner does |
| --- | --- | --- |
| Completed delegate return | Exact scope/artifacts, relevant revision or state, actual checks, risks, and unresolved items. | Inspect the result, resolve conflicts, and integrate; assess assembled acceptance separately. |
| Partial/blocked return | Completed scope, preserved artifacts, block, attempted diagnosis, and a concrete next action. | Reassign, narrow, clarify, or escalate under actual authority. Do not relabel it complete. |
| Ordinary handoff | Known target, next responsibility/action, evidence, open issues, and whether ownership change is intended. | Check intake and signal the accepted responsibility or precise gap. Sending alone is not acceptance. |
| Review/rework loop | Findings linked to the reviewed scope; producer returns dispositions, changes, and refreshed evidence. | Assess addressed and remaining findings against the new state. Review does not silently transfer implementation ownership. |
| Escalation | Decision needed, eligible owner, current evidence/options/impact, and dependent work held. | Decide within authority, request missing information, or route to the correct owner. An unanswered request grants nothing. |
| Recovery | Broken ownership/state, available evidence, bounded restoration, and proposed re-entry. | Establish a valid next assignment/action before normal progression resumes. |

### Make a handoff usable

A concise note can identify sender/recipient, completed scope and artifacts, verification, open risks/questions, requested next action, and ownership status. Durable IDs, typed fields, and machine-readable payloads are useful when an adopting system validates/resumes work automatically; they are not required for every small project.

When an explicit eligible handoff changes ownership, record which responsibility moved and which approvals remain reserved. A request to “review this” does not transfer the whole outcome or grant merge authority. If the target cannot accept, preserve the last established accountable owner and route the intake gap; do not invent a silent ownerless interval.

Escalate material conflicting rules, unclear ownership, a needed operation outside scope, missing required input, or a judgment reserved to another owner. State the concrete decision and provide a reviewable result where possible. An ordinary fix within authorization is rework; restore broken workflow state through recovery; neither needs to become a new standards approval request by habit.

## Constraints

No source packet or tool message overrides higher authority. Do not claim transmission, receipt, execution, verification, or approval merely because a record was prepared. The example outcomes are illustrative.

## Non-Goals

No universal wire contract, automatic ownership transfer, new delegation permission, or external message authorization.

## Related Artifacts

- [Authority owner](contributor-authority.md)
- [Protocol semantics](protocols.md)
- [Worked returns](../../../../examples/bounded-delegation-and-return.md)
- [Repository operations](../RepoManagement/operation-authority.md)
