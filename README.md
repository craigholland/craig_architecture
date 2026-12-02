---
id: craig-architecture-repository
title: "Craig Architecture"
summary: "Establishes Craig Architecture as an independent authoritative guide with local ontology, approved release decisions, and practical agent usability aims."
doc_class: authoritative
template_refs:
  metadata: base_metadata@1.0.0
  content: authoritative_content@1.0.0
status: active
created: 2026-12-02
last_reviewed: 2026-12-02
owners: [craig-holland]
tags: [architecture, repository-scope, authority, independence, documentation-ontology, agent-usability, planning]
related:
  - "docs/Authoritative/Identity/initial-release-scope.md"
  - "docs/Authoritative/Identity/core-profile-obligations.md"
  - "docs/Authoritative/Identity/approval-and-deviation-policy.md"
  - "docs/Planning/initial-release-buildout.md"
  - "docs/Authoritative/Canon/Ontology/Documentation-Ontology.md"
  - "docs/Authoritative/Canon/Ontology/README.md"
supersedes: []
---

# Craig Architecture

## Purpose

Craig Architecture is a top-level, authoritative guide to architectural philosophy, implementation practice, and supporting engineering standards under Craig Holland's authority. This repository defines the guide completely and independently of any other repository or publication.

An explicit aim is for AI agents to understand Craig Architecture easily and comprehensively and to find it reasonably easy to adhere to. Comprehension and practical adherence are design objectives for the documentation, navigation, procedures, examples, and supporting checks.

## Scope

The intended documentation separates language-agnostic architectural canon, language-specific supplements, project-specific bindings, and local subsystem contracts. Neighboring engineering disciplines retain their own responsibilities.

The repository is currently in first-release planning. The local ontology and approved decisions are present; the comprehensive architectural guidance is being planned. This preparation state is distinct from a completed documentation release.

Craig has approved the [comprehensive initial release scope](docs/Authoritative/Identity/initial-release-scope.md), [minimum core-profile obligations](docs/Authoritative/Identity/core-profile-obligations.md), and [approval/deviation policy](docs/Authoritative/Identity/approval-and-deviation-policy.md). The [buildout plan](docs/Planning/initial-release-buildout.md) is prepared for review. The decisions do not authorize publication or adopt every prescription within the broader coverage.

## Binding Decisions

- Craig Holland retains final architectural authority. Research findings, discussion drafts, and proposed topology are inputs to that authority; they do not adopt architectural standards.
- All documentation follows the local [documentation ontology](docs/Authoritative/Canon/Ontology/Documentation-Ontology.md) and [versioned metadata/content templates](docs/Authoritative/Canon/Ontology/README.md).
- Use the canonical document classes: `authoritative`, `planning`, `reviews`, `exploratory`, and `releases`. Document class determines meaning and safe use; `status` records lifecycle. An active research document remains non-binding.
- Downstream documents declare `template_refs` for metadata and content separately. Templates retain their own versions. Keep metadata current as governed content.
- Apply the approved scope, core obligations, and approval policy within their stated boundaries. Practical adherence must be supported while preserving architectural meaning, authority limits, and honest evidence.
- Define required terms, rules, rationale, procedures, templates, and examples within this repository. The guide speaks directly in its own terms, without explaining itself through older versions, other projects, or historical influences. External repositories and publications do not supply inherited authority or required reading.

## Constraints

Folder placement, metadata, and content should agree. Same-class conflicts use explicit supersession and scope; a newer review date alone does not establish precedence. Proposed additional ontology axes require a separate ontology decision.

Maintain nearby links and ownership. Machine-readable supporting artifacts retain their native format and are identified by their governing documentation.

Keep authoring research and source lineage separate from the authoritative guide and adopter reading routes. Retained research is non-binding evidence for maintainers. The guide, its required templates, and its examples must remain understandable and usable when that research and all external sources are unavailable.

## Non-Goals

This preparation does not create an executable framework, shared library, release, external publication, or the comprehensive canon itself. Detailed topology, work-package execution, and new normative content follow the plan's review and authority boundaries.

## Related Artifacts

- [Approved initial release scope](docs/Authoritative/Identity/initial-release-scope.md)
- [Approved core-profile obligations](docs/Authoritative/Identity/core-profile-obligations.md)
- [Approved approval and deviation policy](docs/Authoritative/Identity/approval-and-deviation-policy.md)
- [Initial release buildout plan for review](docs/Planning/initial-release-buildout.md)
- [Documentation ontology](docs/Authoritative/Canon/Ontology/Documentation-Ontology.md)
- [Ontology templates and composition](docs/Authoritative/Canon/Ontology/README.md)
- [Base metadata template](docs/Authoritative/Canon/Ontology/base_metadata.md)
- [Authoritative content template](docs/Authoritative/Canon/Ontology/authoritative_content.md)
- [Planning content template](docs/Authoritative/Canon/Ontology/planning_content.md)
- [General content template](docs/Authoritative/Canon/Ontology/general_content.md)
