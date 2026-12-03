---
id: craig-architecture-docs-authoritative-canon-agenticdevelopment-readme
title: Agentic Development Decision Routes
summary: Routes bounded AI work through authority, composition, protocols, workflows,
  and runtime alignment.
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
- ../../Identity/core-profile-obligations.md
- ../Architecture/LocalContracts/README.md
- ../../../../templates/agent-work-record.md
- ../Planning/README.md
supersedes: []
---

# Agentic Development Decision Routes

## Purpose

Help a contributor find the smallest useful working arrangement and carry an authorized task through a truthful return.

## Scope

Portable development guidance under the approved [core](../../Identity/core-profile-obligations.md). The [contributor authority owner](contributor-authority.md) owns assignment, delegation, accountability, and handoff authority. These pages explain that foundation. Catalogs and aids are selectable patterns, not a required agent framework.

## Binding Decisions

### Start with the task

1. Read the current assignment, actual host/project instructions, and the affected [local contracts](../Architecture/LocalContracts/README.md). Identify the outcome, permitted operations, acceptance expectations, constraints, and eligible decision owner.
2. Use [composition](composition-and-capabilities.md) to decide whether direct work is sufficient. Use delegation only when authorized and useful.
3. Make progress, checks, unresolved conditions, and the next action inspectable. A short work note may suffice; use the [work record aid](../../../../templates/agent-work-record.md) when it reduces reconstruction.

| Need | Read | Result |
| --- | --- | --- |
| Understand the model | [Vocabulary](glossary.md), [composition](composition-and-capabilities.md) | Separate accountability, actor, capability, state, and workflow. |
| Choose responsibilities or capabilities | [Role/specialist patterns](role-and-specialist-catalog.md), [capability catalog](capability-catalog.md) | Select only relevant responsibilities and reusable techniques. |
| Delegate, return, transfer, or unblock work | [Authority owner](contributor-authority.md), [boundary transitions](delegation-handoff-and-escalation.md) | Keep scope and ownership explicit without redundant approval. |
| Ground or intake a concrete change | [Planning routes](../Planning/README.md), actual architecture/contract owners | Discover relevant surfaces, prepare bounded technical guidance, and assess assembled acceptance. |
| Define repeatable work | [Protocols](protocols.md), [workflow composition](workflows.md) | Describe inputs, allowed work, decisions, returns, and loops. |
| Consider parallel work | [Capacity and integration](capacity-and-coordination.md) | Distinguish planning assumptions from actual availability and establish recomposition. |
| Create runtime-facing instructions/assets | [Bindings and materialization](bindings-and-materialization.md) | Keep portable meaning, project choices, and runtime representation traceable. |
| Diagnose drift or trust a result | [Traceability and validation](traceability-drift-and-validation.md) | Check actual alignment and state what the evidence proves. |

### Choose only the needed machinery

A small project may use one contributor, one scoped assignment, a coherent parent contract, and a concise return. [The sequential example](../../../../examples/single-contributor-workflow.md) demonstrates that path. An [authorized delegation example](../../../../examples/bounded-delegation-and-return.md) adds specialist work and integration. A [materialization example](../../../../examples/runtime-projection-and-drift.md) adds generated assets only when a project chooses them.

These examples define their own decisions and illustrative observations. They are not executed agent trials. Additional schemas, fixed rosters, automated gates, and orchestration services need an explicit adopting scope and their applicable authority.

## Constraints

The ontology governs guide documents. A workflow form is a content aid, not a new documentation class. Reader routes depend only on local guidance and self-contained examples.

## Non-Goals

No automatic delegation, provider selection, runtime installation, fixed task hierarchy, or claim of independent review.

## Related Artifacts

- [Assignment authority](contributor-authority.md)
- [Core](../../Identity/core-profile-obligations.md)
- [Local contracts](../Architecture/LocalContracts/README.md)
- [Work record aid](../../../../templates/agent-work-record.md)
