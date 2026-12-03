---
id: craig-architecture-docs-authoritative-canon-agenticdevelopment-bindings-and-materialization
title: Project Bindings and Runtime Materialization
summary: Separates portable semantics, adopting choices, runtime projections, discovery,
  and asset ownership.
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
- ../../../../templates/agent-runtime-mapping.md
- traceability-drift-and-validation.md
- contributor-authority.md
- ../../../../examples/runtime-projection-and-drift.md
supersedes: []
---

# Project Bindings and Runtime Materialization

## Purpose

Let different projects and runtimes implement the same meanings without granting runtime files a new source of authority.

## Scope

Projects that describe agentic work and optionally maintain runtime-facing instructions/configuration. This is portable guidance, not a vendor configuration reference.

## Binding Decisions

### Keep the layers explicit

| Layer | Owns | Example |
| --- | --- | --- |
| Portable guide | Concepts, applicable core meaning, and selectable patterns. | Assignment/accountability distinction and handoff semantics. |
| Project binding | Selected responsibilities, actual participants/authority, workflows, artifacts, capacity assumptions, and local constraints. | One contributor, a Markdown return, no delegation, separate publication decision. |
| Runtime representation | Environment-facing projection of those choices and discoverable entry routes. | A concise instruction file or generated actor/workflow index. |

A runtime asset can help discover permission; it cannot grant an operation absent from its governing assignment/binding. Platform layout and filenames stay in the project's runtime binding. Do not require one engine or directory tree for every project.

### Materialize only what is needed

Possible families include orientation/configuration, role projections, actor descriptors, mode summaries, workflow surfaces, protocol references, and skills. Maintain the distinctions when several families share one file. No project needs to produce every family.

Identify required versus optional assets and an explicit discovery route. Use stable local references or IDs where useful. A manifest may centralize many generated surfaces; a small hand-maintained setup may use a short mapping. Link portable meaning, selected binding, template/renderer inputs when used, and runtime destination. The [mapping aid](../../../../templates/agent-runtime-mapping.md) provides a proportionate record.

### Choose a maintenance strategy

| Strategy | Durable owner and update path |
| --- | --- |
| Hand maintained | Identified owner edits the runtime representation and checks semantic alignment with its sources. |
| Generated | Binding/template/renderer inputs own durable meaning; regenerate affected output through the declared mechanism and verify the result. A direct output edit alone is not a durable upstream change. |
| Mixed | Explicitly partition owned regions and define preservation, regeneration, and validation behavior. A label saying “mixed” cannot itself prevent overwrite. |

Distinguish copied text expected to match, adapted text expected to preserve meaning, and derived metadata/paths. Keep generated-surface notices truthful. An instruction claiming generated ownership is not proof that a generator exists or has run. A change to ownership/maintenance strategy belongs with its actual owner; an output-local toggle does not silently change it.

When a semantic change is needed, find its highest owning layer: portable standard, project choice, or renderer/layout detail. Change there under applicable authority, then reconcile dependent projections. Formatting or discovery fixes may be runtime-local when they preserve meaning and the bound strategy allows it. Refresh affected assets rather than churning unrelated output.

### Keep template meanings separate

Ontology metadata/content templates govern documentation shape. Work-record and recipe aids help write content. Runtime templates render adopting choices. Their versions and ownership are distinct. A generated actor descriptor does not become an ontology template, a role, or the project authority policy.

## Constraints

Adoption does not authorize installation, runtime execution, publication, or access to credentials. Stronger mandatory manifests, maintenance schemas, and regeneration gates require explicit adoption and their governing decision.

## Non-Goals

No universal materialization schema, platform path, generator, agent roster, or automatic preservation of freeform mixed content.

## Related Artifacts

- [Mapping aid](../../../../templates/agent-runtime-mapping.md)
- [Validation/drift](traceability-drift-and-validation.md)
- [Authority](contributor-authority.md)
- [Worked projection](../../../../examples/runtime-projection-and-drift.md)
