---
id: craig-architecture-docs-authoritative-canon-agenticdevelopment-glossary
title: Agentic Development Vocabulary
summary: Defines the independent concepts used to describe accountable AI work without
  prescribing a runtime hierarchy.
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
- composition-and-capabilities.md
- workflows.md
- ../Architecture/evolution-and-reviewability.md
supersedes: []
---

# Agentic Development Vocabulary

## Purpose

Provide a shared vocabulary that keeps responsibility, capability, workflow, and authority from collapsing into one label.

## Scope

Terminology for development work. These are conceptual distinctions; they do not require corresponding classes, services, files, or a one-to-one role/actor mapping.

## Binding Decisions

| Term | Meaning | Practical distinction |
| --- | --- | --- |
| Assignment | Authorized outcome, scope, acceptance expectations, constraints, and authority to act. | A capability or role name cannot widen it. |
| Role | A responsibility/accountability pattern. | A role definition is distinct from the human or runtime executing it. |
| Actor / runtime instance | A concrete participant executing work in a context. | One actor can perform several responsibilities sequentially; that does not establish independent review. |
| Accountable contributor / parent | The broader boundary assembling and answering for an assigned outcome. | “Parent” describes a relationship to bounded delegated work, not a mandatory agent type. |
| Specialist | A narrower delegated actor with a focused assignment, useful capabilities, constraints, and a return path. | A reusable skill alone is not another actor. |
| Archetype | A reusable role or specialist pattern for project refinement. | A catalog entry does not appoint a live participant. |
| Skill | A bounded reusable capability: knowledge, technique, procedure, or verification method. | A host skill may have a specific file format; this portable concept does not require it. |
| Tool | A mechanism an actor can invoke. | Available mechanism, knowledge of its use, and permission to use it are separate. |
| Mode | The current execution state/context, such as implementation or review. | Changing state does not change ownership or grant an operation. |
| Protocol | Semantics of one action family: entry conditions, allowed work, inputs, outputs, exit, and exceptional return. | The same verb may be used in several recipes. |
| Workflow / recipe | A composition of protocol steps, actor slots, artifacts, branches/loops, and exit states. | A recipe sequences meaning; project bindings choose actual participants and surfaces. |
| Actor slot | A symbolic responsibility in a workflow, such as producer or reviewer. | A slot is bound to an eligible participant, not assumed to be a particular account. |
| Artifact kind | An abstract work/evidence surface, such as an assignment or review outcome. | It may bind to a note, file, record, or provider surface. |
| Review pass | An evaluation lens within review, such as architecture or product. | A pass is neither a new role nor another protocol or mode. |
| Delegation / return | Bounded work assignment and its completion, partial, blocked, or escalated response. | Parent accountability is retained unless eligible explicit handoff changes it. |
| Handoff / intake | Transfer of completed or clarified state to a known recipient for an explicit next action, and its reception. | Sending a packet does not prove valid intake or an ownership transfer. |
| Escalation | A concrete request to an eligible broader decision owner when progress needs authority, judgment, or input outside scope. | It is not an automatic grant or an ordinary correction loop. |
| Recovery | Restoring workable ownership, state, or contract integrity when ordinary progression is unsafe or unclear. | It is distinct from fixing a known defect under a valid assignment. |
| Planning capacity | Governed assumptions about eligible capacity for shaping work. | A snapshot is not live availability, queue state, or a lease. |
| Binding | A project's explicit selection/refinement of portable concepts and authority. | It supplies local participants, paths, formats, and gates. |
| Materialization / projection | Runtime-facing representation of portable meaning and project choices. | It is not a new authority merely because a runtime reads it. |
| Maintenance mode | How a surface is maintained: hand maintained, generated, or explicitly partitioned mixed ownership. | It concerns asset ownership; it is distinct from an execution mode. |
| Drift | A material mismatch between a representation, its owner, and the expectations that apply. | Cosmetic variation need not mean a semantic difference. |

“Explore” and “Exploit,” when describing architectural maturity or evolutionary posture, do not define runtime execution modes. Exploration may use analysis, implementation, and review; mature operations can still require recovery. A project that uses those words in runtime settings defines that separate meaning and does not infer authority from the label.

## Constraints

Use the owning guide for requirements. Vocabulary does not approve a new process or force every concept into an artifact.

## Non-Goals

No universal enum, parent/specialist inheritance hierarchy, role roster, or cross-tool interchange schema.

## Related Artifacts

- [Authority](contributor-authority.md)
- [Composition](composition-and-capabilities.md)
- [Workflow semantics](workflows.md)
- [Evolution](../Architecture/evolution-and-reviewability.md)
