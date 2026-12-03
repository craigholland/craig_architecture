---
id: craig-architecture-repository
title: Craig Architecture
summary: Establishes Craig Architecture as an independent authoritative guide with
  local ontology, approved release decisions, and practical agent usability aims.
doc_class: authoritative
template_refs:
  metadata: base_metadata@1.0.0
  content: authoritative_content@1.0.0
status: active
created: 2026-12-02
last_reviewed: 2026-12-02
owners:
- craig-holland
tags:
- architecture
- repository-scope
- authority
- independence
- documentation-ontology
- agent-usability
- planning
related:
- docs/Authoritative/Identity/initial-release-scope.md
- docs/Authoritative/Identity/core-profile-obligations.md
- docs/Authoritative/Identity/approval-and-deviation-policy.md
- docs/Authoritative/Canon/Ontology/Documentation-Ontology.md
- docs/Authoritative/Canon/Ontology/README.md
- docs/README.md
- docs/Authoritative/Canon/Architecture/README.md
- docs/Authoritative/Canon/DomainModeling/README.md
- docs/Authoritative/Canon/Persistence/README.md
- docs/Authoritative/Canon/IdentityAndAuthority/README.md
- docs/Authoritative/Canon/Architecture/LocalContracts/README.md
- docs/Authoritative/Canon/AgenticDevelopment/README.md
- docs/Authoritative/Canon/Planning/README.md
- docs/Authoritative/Canon/Verification/README.md
- docs/Authoritative/Canon/CI/README.md
- docs/Authoritative/Canon/RepoManagement/README.md
- docs/Authoritative/Canon/Supplements/README.md
- docs/Authoritative/Canon/Adoption/README.md
supersedes: []
---

# Craig Architecture

## Purpose

**Build dirty in a clean way.** Start with the simplest design that keeps important rules, responsibilities, and dependencies clear. Learn by building; add structure when a real change shows you need it. The goal is software that people and AI collaborators can understand and change safely, not a perfect folder tree on day one.

Give each rule an obvious owner. Keep the rules of the problem independent of screens, databases, and providers. Let application code coordinate the work, and supply external capabilities through boundaries the application understands. Calls can go out to a database while source dependencies still point inward.

## Scope

Craig Architecture is a self-contained, language-independent guide. Start with the [architectural principles](docs/Authoritative/Canon/Architecture/principles.md) for the philosophy, or pick the [task route](docs/README.md) closest to what you need to change.

## Binding Decisions

### One possible arrangement

For a booking app, one way to make the seam visible is:

```text
backend/
  domain/    Owns booking rules, such as rejecting an end before the start.
  services/  Coordinates booking and defines the storage capability it needs.
  database/  Implements that capability with the chosen storage technology.
```

The database adapter depends on the service's storage contract; the service does not import the database adapter. Try the booking rule without a database, then check the adapter against the storage contract. A small app can keep these responsibilities in fewer files. This is an illustration, not a required layout or a claim about transaction guarantees. See [boundaries and composition](docs/Authoritative/Canon/Architecture/boundaries-and-composition.md) for the mechanics.

### Use a practice or adopt the core

- **Use one practice.** For example, start with [local contracts](docs/Authoritative/Canon/Architecture/LocalContracts/local-contracts.md) to show who owns a code area, what it can depend on, and how to check it. Follow the practice's actual prerequisites and your project's applicable rules. Using it alone does not claim core conformance.
- **Formally adopt the core.** Start with the [active core profile](profiles/core.md) and [selection and version policy](docs/Authoritative/Identity/initial-profile-and-version-policy.md). Record the full immutable guide commit, accountable owner, scope, applicability, and known gaps. The collection has no assigned release version. The [adoption route](docs/Authoritative/Canon/Adoption/README.md) explains the binding and how to make a supported claim.

### Authority and documentation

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

This buildout creates an independent documentation guide. It does not require a shared runtime framework or uniform application model. New normative meaning, independent review, and publication follow the approved authority boundaries; current checks do not establish a completed release.

## Related Artifacts

- [Architecture topics](docs/Authoritative/Canon/Architecture/README.md)
- [All task routes](docs/README.md)
- [Core obligations](docs/Authoritative/Identity/core-profile-obligations.md)
- [Adoption guidance](docs/Authoritative/Canon/Adoption/README.md)
- [Approved scope](docs/Authoritative/Identity/initial-release-scope.md) and [approval and deviation policy](docs/Authoritative/Identity/approval-and-deviation-policy.md)
- [Documentation ontology and templates](docs/Authoritative/Canon/Ontology/README.md)
