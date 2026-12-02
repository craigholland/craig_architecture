---
id: craig-architecture-ontology-templates
title: Ontology Templates
summary: Defines local document composition, independently versioned templates, and metadata maintenance for Craig Architecture.
doc_class: authoritative
template_refs:
  metadata: base_metadata@1.0.0
  content: authoritative_content@1.0.0
status: active
created: 2026-12-02
last_reviewed: 2026-12-02
owners: [craig-holland]
tags: [ontology, documentation, templates, metadata, versioning]
related:
  - ./Documentation-Ontology.md
  - ./base_metadata.md
  - ./authoritative_content.md
  - ./planning_content.md
  - ./general_content.md
  - ../../../../README.md
supersedes: []
---

# Ontology Templates

## Purpose

Define how Craig Architecture documents combine shared metadata with a body appropriate to their class. Keep artifacts lightweight to author and structured enough for review, reuse, and machine interpretation.

## Scope

This directory supplies the complete local ontology and template set. [Documentation Ontology](Documentation-Ontology.md) defines class meaning, trust, safe use, and precedence; this document governs composition and template versions. Adopting projects can use these artifacts from their pinned Craig Architecture snapshot.

## Binding Decisions

### Composition

Documents begin with [base metadata](base_metadata.md), followed by the applicable content template:

| `doc_class` | Content template |
| --- | --- |
| `authoritative` | [authoritative_content@1.0.0](authoritative_content.md) |
| `planning` | [planning_content@1.0.0](planning_content.md) |
| `reviews`, `exploratory`, `releases` | [general_content@1.0.0](general_content.md) |

Metadata identifies class and lifecycle separately. The general body template does not make its three classes interchangeable. Interpret every artifact through the ontology's class meanings.

### Independent template versions

Each template is a native versioned artifact with its own `template_id`, `template_kind`, and `template_version`. Content templates also identify applicable classes. These template headers describe the schema artifact itself; ordinary documents use the shared metadata contract.

The active set is `base_metadata@1.0.0`, `authoritative_content@1.0.0`, `planning_content@1.0.0`, and `general_content@1.0.0`.

An ordinary document declares metadata and content versions separately:

```yaml
template_refs:
  metadata: base_metadata@1.0.0
  content: planning_content@1.0.0
```

A single scalar `template_version` does not express ordinary document conformance. Templates can evolve independently; a change to one does not force the others to change.

Use semver-like template versioning:

- Major: incompatible structural or semantic change.
- Minor: compatible extension or additional required guidance.
- Patch: clarification, example, or editorial cleanup without schema impact.

### Metadata maintenance

Metadata is governed content. When editing a document meaningfully, review its `summary`, `last_reviewed`, `tags`, `related`, and relevant `status` or `supersedes` values. Keep the metadata honest about current purpose, neighbors, ownership, and review state. Git records raw edits; `last_reviewed` records deliberate content review.

## Constraints

Keep metadata compact and useful. Match `template_refs` to the actual templates followed. Class meanings and authority boundaries are defined by the local ontology; structural conformance alone does not supply approval or permission to act.

## Non-Goals

This composition model does not introduce additional ontology axes or dedicated content templates for the three classes using general content. Such changes require explicit adoption through the approval policy.

## Related Artifacts

- [Documentation ontology](Documentation-Ontology.md)
- [Base metadata](base_metadata.md)
- [Authoritative content](authoritative_content.md)
- [Planning content](planning_content.md)
- [General content](general_content.md)
- [Craig Architecture](../../../../README.md)
