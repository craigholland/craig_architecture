---
id: craig-architecture-persistence-schema-evolution
title: Schema Evolution and Migration Governance
summary: Explains deliberate stored-data evolution, active-version compatibility,
  migration review, and recovery.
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
- state
- core-guidance
related:
- ../../Identity/core-profile-obligations.md
- README.md
- ../../../../templates/schema-change-plan.md
- ../../../../examples/state-recovery-and-schema-change.md
supersedes: []
---

# Schema Evolution and Migration Governance

## Purpose

Keep changes to stored structure and meaning consistent with domain rules, active consumers, and the authorized operation.

## Scope

Use when persisted data, constraints, serialization, or schema changes. This explains the [core](../../Identity/core-profile-obligations.md) obligations for ownership, explicit behavior, bounded authority, meaningful verification, and deliberate evolution. The chosen storage stack and migration mechanism belong to the project binding.

## Binding Decisions

### Review the semantic delta

Identify the owning model, stored meaning before/after, affected readers/writers, and public contract consequences. Consider identity mapping, foreign references, null/unknown meaning, units/precision, defaults, uniqueness, ordering, time representation, and relevant indexes or constraints. Structural similarity does not prove that a rename, cast, or default preserves meaning.

For a rename under the selected [Record Identity Standard](record-identity-standard.md#technical-requirements-in-the-selected-scope), check the same existing UUIDs and foreign references before and after; do not recreate the records through the new-identity path. The [disposable request/note example](../../../../examples/python/README.md#owned-surfaces-and-claims) shows the retention check for one business-reference column rename, not proof for another stack or migration.

Where a stack uses model metadata or schema declarations, identify the canonical discovery surface used by its tooling and the intended completeness check. Keep tool setup and external resource construction explicit. Shared declarations, registries, deterministic constraint naming, and generated migrations can be useful stack-specific choices; they are not universal architecture requirements.

### Follow the bound migration mechanism

Use the project's authorized schema-change process and record what actually produced the revision or operation. Generation can discover structural changes but may miss rename intent, data transformation, provider-specific behavior, or operational sequencing. Review the resulting operations against intended meaning. A hand-authored or generated file is not safe merely because of its origin.

A project may require autogeneration for its supported stack and constrain how generated operations are corrected. Another may use explicitly reviewed scripts or another declared mechanism. Do not infer a universal ban on manual revisions, one metadata base, or one migration tool. A new shared requirement needs its own governing decision.

### Plan compatibility and execution

Consider fresh initialization and upgrade from the supported prior states separately. In a rolling change, identify which old/new readers and writers can coexist. Expansion, bounded backfill, validation, cutover, and later contraction can reduce incompatible transitions when the deployment supports them. Dual writing needs defined ownership and competing-update handling; it is not automatically safe.

Backfills need a way to detect invalid or ambiguous source data, avoid overwriting newer writes, report partial progress, and resume safely if interrupted. Choose transaction scope and operational limits according to the actual store and workload. Stop or quarantine unresolved transformations rather than invent a domain fact to make the migration pass.

Describe the recovery path: rollback, roll-forward, restore plus reconciliation, or another verified procedure. A downgrade script does not prove lossless rollback after new data has been accepted. State irreversible transformations and the point after which old software cannot safely return. Removing or replacing migration history can affect deployed databases and supported upgrades; it requires authority for that scope under project governance, beyond merely editing a file.

### Supply meaningful evidence

Check important constraints, registry/discovery completeness where used, supported upgrade paths, representative existing data, invalid data, mixed-version behavior, interruption/resume, and recovery as applicable. Test relevant dialect/engine behavior against the actual integration rather than assuming a simplified fixture proves it. Review data exposure and retained payloads with their governing owners when affected.

The [schema-plan aid](../../../../templates/schema-change-plan.md) and [worked change](../../../../examples/state-recovery-and-schema-change.md) provide a proportionate starting point. They do not grant deployment, reset, data deletion, or publication authority.

## Constraints

A migration's authoring, review, approval, execution, and release are distinct responsibilities under the applicable governance. Record actual commands/input state and limits of verification. No schema-changing commands are executed by this guide.

## Non-Goals

No universal ORM foundation, generator-only policy, migration filename rule, zero-downtime promise, or destructive reset procedure is adopted.

## Related Artifacts

- [Persistence route](README.md)
- [Schema-change plan aid](../../../../templates/schema-change-plan.md)
- [Worked change/recovery case](../../../../examples/state-recovery-and-schema-change.md)
