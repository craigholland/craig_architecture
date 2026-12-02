---
id: craig-architecture-repository
title: "Craig Architecture"
summary: "Defines repository purpose, approved release decisions, agent usability aims, documentation ontology, and buildout entry points."
doc_class: authoritative
template_refs:
  metadata: base_metadata@1.0.0
  content: authoritative_content@1.0.0
status: active
created: 2026-12-02
last_reviewed: 2026-12-02
owners: [craig-holland]
tags: [architecture, repository-scope, documentation-ontology, agent-usability, planning]
related:
  - "docs/Authoritative/Identity/initial-release-scope.md"
  - "docs/Authoritative/Identity/core-profile-obligations.md"
  - "docs/Authoritative/Identity/approval-and-deviation-policy.md"
  - "docs/Planning/initial-release-buildout.md"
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

An explicit aim is for AI agents to understand Craig Architecture easily and comprehensively and to find it reasonably easy to adhere to. Comprehension and practical adherence are design objectives for the documentation, navigation, procedures, examples, and supporting checks.

## Scope

The intended documentation separates language-agnostic architectural canon, language-specific supplements, project-specific bindings, and local subsystem contracts. Neighboring engineering disciplines retain their own responsibilities.

The repository is currently in research and first-release planning. The historical study examines Multi-Agent Environment, Context Atlas, Old Coots, and Koios Cold; the Simba study examines domain-modeling heritage and its relevance to the philosophy.

Craig has approved the [comprehensive initial release scope](docs/Authoritative/Identity/initial-release-scope.md), [minimum core-profile obligations](docs/Authoritative/Identity/core-profile-obligations.md), and [approval/deviation policy](docs/Authoritative/Identity/approval-and-deviation-policy.md). The [buildout plan](docs/Planning/initial-release-buildout.md) is prepared for review. The decisions do not authorize publication or adopt every prescription within the broader coverage.

## Binding Decisions

- Craig Holland retains final architectural authority. Research findings, discussion drafts, and proposed topology are inputs to that authority; they do not adopt architectural standards.
- All documentation follows the linked Old Coots documentation ontology and its versioned metadata/content templates. The baseline inspected is development commit `f64f8b75f266e39f1b57bcffd666a99bf7600391`.
- Use the canonical document classes: `authoritative`, `planning`, `reviews`, `exploratory`, and `releases`. Document class determines meaning and safe use; `status` records lifecycle. An active research document remains non-binding.
- Downstream documents declare `template_refs` for metadata and content separately. Templates retain their own versions. Keep metadata current as governed content.
- Apply the approved scope, core obligations, and approval policy within their stated boundaries. Practical adherence must be supported while preserving architectural meaning, authority limits, and honest evidence.

## Constraints

Folder placement, metadata, and content should agree. Same-class conflicts use explicit supersession and scope; a newer review date alone does not establish precedence. Proposed additional ontology axes require a separate ontology decision.

Maintain nearby links and ownership. Machine-readable supporting artifacts retain their native format and are identified by their governing documentation; the Simba manifest is supporting source evidence, not an architectural specification.

## Non-Goals

This preparation does not create an executable framework, shared library, release, external publication, or the comprehensive canon itself. Detailed topology, work-package execution, and new normative content follow the plan's review and authority boundaries.

## Related Artifacts

- [Approved initial release scope](docs/Authoritative/Identity/initial-release-scope.md)
- [Approved core-profile obligations](docs/Authoritative/Identity/core-profile-obligations.md)
- [Approved approval and deviation policy](docs/Authoritative/Identity/approval-and-deviation-policy.md)
- [Initial release buildout plan for review](docs/Planning/initial-release-buildout.md)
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
