---
id: craig-architecture-schema-change-plan-aid
title: Schema Change Plan Aid
summary: Provides a proportionate checklist of stored meaning, compatibility, execution,
  and recovery decisions.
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
- persistence
- schema-evolution
- authoring-aid
related:
- ../docs/Authoritative/Canon/Persistence/schema-evolution.md
- ../examples/state-recovery-and-schema-change.md
- state-boundary-decision.md
supersedes: []
---

# Schema Change Plan Aid

## Purpose

Help an owner make a schema or stored-data change reviewable and executable under project governance.

## Scope

A content aid for [schema evolution](../docs/Authoritative/Canon/Persistence/schema-evolution.md). Apply the project's ontology, planning conventions, and actual migration mechanism. A short existing plan can be sufficient; this aid adds no native template or universal process gate.

## Binding Decisions

### Prepare the concrete change

| Topic | Applicable detail |
| --- | --- |
| Intent | Owning concept/invariant; stored meaning before/after; affected consumers. |
| Inputs | Supported schema/data versions; representative valid/invalid data; active writers/readers and actual engine constraints. |
| Mechanism | Bound tool/command or reviewed script; model discovery; resulting revision/operations and their review. |
| Compatibility | Expansion/cutover/contraction where useful; mixed versions; defaults, units, unknowns, and interface consequences. |
| Data transformation | Mapping, ambiguous/invalid rows, competing writes, interruption/resume, progress and reconciliation. |
| Execution | Scope, owner/authorization, prerequisites, sequencing, stop conditions, and evidence capture. |
| Recovery | Rollback/roll-forward/restore choice, retained inputs, irreversible point, and external effects needing reconciliation. |
| Acceptance | Fresh initialization and supported upgrades as needed; meaningful constraints, integration, concurrency, and recovery checks. |

State what ran separately from what is planned. Link exact approval/deviation evidence when applicable. Do not assume that generating a revision authorizes executing it against a shared environment.

## Constraints

Use the authorized project mechanism; no command here changes a schema or resets migration history. Authoring, independent review, approval, and execution remain distinct responsibilities.

## Non-Goals

No universal generator, revision format, downtime target, destructive reset, or additional document class is prescribed.

## Related Artifacts

- [Schema guidance](../docs/Authoritative/Canon/Persistence/schema-evolution.md)
- [Worked schema/recovery case](../examples/state-recovery-and-schema-change.md)
- [State-decision aid](state-boundary-decision.md)
