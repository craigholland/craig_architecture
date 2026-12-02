---
id: craig-architecture-repository
title: "Craig Architecture"
summary: "Defines this repository purpose, current scope, Owner authority, documentation ontology, and research entry points."
doc_class: authoritative
template_refs:
  metadata: base_metadata@1.0.0
  content: authoritative_content@1.0.0
status: active
created: 2026-12-02
last_reviewed: 2026-12-02
owners: [craig-holland]
tags: [architecture, repository-scope, documentation-ontology, research]
related:
  - "docs/Authoritative/Identity/initial-release-scope.md"
  - "docs/Authoritative/Identity/core-profile-obligations.md"
  - "docs/studies/craig-architecture-historical-evolution.md"
  - "docs/studies/craig-architecture-research-findings.md"
  - "docs/studies/source-inventory.md"
  - "docs/studies/simba-architecture-study.md"
  - "docs/studies/simba-source-inventory.md"
  - "https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/Ontology/Documentation-Ontology.md"
supersedes: []
---

# Craig Architecture

## Purpose

The independent home for Craig Architecture: an evolving body of architectural philosophy, implementation guidance, and supporting engineering standards under Craig Holland's authority.

## Scope

The intended documentation separates language-agnostic architectural canon, language-specific supplements, project-specific bindings, and local subsystem contracts. Neighboring engineering disciplines retain their own responsibilities.

The repository is currently in research and first-release definition. The historical study examines Multi-Agent Environment, Context Atlas, Old Coots, and Koios Cold; the Simba study examines domain-modeling heritage and its relevance to the philosophy.

Craig has approved the [comprehensive initial release scope](docs/Authoritative/Identity/initial-release-scope.md) and [minimum core-profile obligations](docs/Authoritative/Identity/core-profile-obligations.md). Standards/deviations approval policy remains under discussion. These decisions do not authorize publication or adopt every prescription within the broader coverage.

## Binding Decisions

- Craig Holland retains final architectural authority. Research findings, discussion drafts, and proposed topology are inputs to that authority; they do not adopt architectural standards.
- All documentation follows the linked Old Coots documentation ontology and its versioned metadata/content templates. The baseline inspected is development commit `f64f8b75f266e39f1b57bcffd666a99bf7600391`.
- Use the canonical document classes: `authoritative`, `planning`, `reviews`, `exploratory`, and `releases`. Document class determines meaning and safe use; `status` records lifecycle. An active research document remains non-binding.
- Downstream documents declare `template_refs` for metadata and content separately. Templates retain their own versions. Keep metadata current as governed content.

## Constraints

Folder placement, metadata, and content should agree. Same-class conflicts use explicit supersession and scope; a newer review date alone does not establish precedence. Proposed additional ontology axes require a separate ontology decision.

Maintain nearby links and ownership. Machine-readable supporting artifacts retain their native format and are identified by their governing documentation; the Simba manifest is supporting source evidence, not an architectural specification.

## Non-Goals

This phase does not create an executable framework, shared library, release, external publication, or a definitive new architecture. The proposed repository topology and approval policy remain under discussion.

## Related Artifacts

- [Approved initial release scope](docs/Authoritative/Identity/initial-release-scope.md)
- [Approved core-profile obligations](docs/Authoritative/Identity/core-profile-obligations.md)
- [Historical evolution](docs/studies/craig-architecture-historical-evolution.md)
- [Research findings and open questions](docs/studies/craig-architecture-research-findings.md)
- [Source inventory and inspection method](docs/studies/source-inventory.md)
- [Simba modeling study and opinion assessment](docs/studies/simba-architecture-study.md)
- [Simba sources and inspection limits](docs/studies/simba-source-inventory.md)

- [Documentation ontology](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/Ontology/Documentation-Ontology.md)
- [Ontology templates and composition](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/Ontology/README.md)
- [Base metadata template](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/Ontology/base_metadata.md)
- [Authoritative content template](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/Ontology/authoritative_content.md)
- [Planning content template](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/Ontology/planning_content.md)
- [General content template](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/Ontology/general_content.md)
