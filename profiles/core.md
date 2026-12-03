---
id: craig-architecture-profiles-core
title: Core Profile Candidate
summary: Map the approved ten universal and seven conditional obligations without
  adding stronger guarantees.
doc_class: planning
template_refs:
  metadata: base_metadata@1.0.0
  content: planning_content@1.0.0
status: draft
created: '2026-12-02'
last_reviewed: '2026-12-02'
owners:
- craig-holland
tags:
- adoption
- candidate
related:
- README.md
- ../docs/Authoritative/Identity/core-profile-obligations.md
supersedes: []
---

# Core Profile Candidate

## Objective

Prepare an inspectable core profile for reserved review, not activate it.

## Inputs

The approved [core owner](../docs/Authoritative/Identity/core-profile-obligations.md) and [approval policy](../docs/Authoritative/Identity/approval-and-deviation-policy.md) govern. [core.json](core.json) is native candidate lookup data.

## Proposed Work

The proposed handles U01–U10 map one-to-one to the approved universal rows; C01–C07 map one-to-one to the conditional concerns. The JSON carries exact text and owner section pointers. [Profile directory](README.md) defines the format. No separate state, authority, automation, assurance or stack candidate is included.

Universal obligations cannot be marked inapplicable. Conditional concerns need an actual scope rationale. Supporting reading and related links explain application without expanding the requirement set.

## Sequencing

Review this mapping with the version/compatibility proposal. Preserve candidate lifecycle and null collection version until the reserved approval is recorded against an identifiable revision. Later publishing remains separately authorized.

## Risks And Unknowns

Stable handle semantics, profile activation and first release/version semantics are reserved decisions. This mapping is not a conformance certificate or published release.

## Exit Criteria

All seventeen statements resolve exactly to their active canonical owner; checked local closure and actual evidence accompany the candidate. Approval is explicit and never inferred from validation.

## Related Artifacts

- [Profile directory](README.md)
- [Core owner](../docs/Authoritative/Identity/core-profile-obligations.md)
- [Adoption routes](../docs/Authoritative/Canon/Adoption/README.md)
