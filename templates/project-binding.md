---
id: craig-architecture-templates-project-binding
title: Project Architecture Binding Aid
summary: Provide a concise optional record without duplicating shared standards.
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
- adoption
- navigation
related:
- ../docs/Authoritative/Canon/Adoption/README.md
- ../docs/Authoritative/Identity/approval-and-deviation-policy.md
supersedes: []
---

# Project Architecture Binding Aid

## Purpose

Support proportionate adoption records.

## Scope

Optional aid under the approved core and approval policy. Copy into the project with actual metadata and appropriate class.

## Binding Decisions

### Record the needed facts

Exact source repository and full commit; assigned release label or unreleased state; selected profile/revision and approval state; scope/exclusions; accountable project owner; local contracts; universal obligation evidence/gaps; each conditional applicability/rationale; selected supplements; local choices/decisions/deviations; verification and migration owner/acceptance.

Start a proposed change as `planning`. Record technical findings as `reviews`; use `authoritative` for an actual adopted decision within its authority. Replace placeholders and use the local ontology. Link existing owners/evidence instead of copying their prose. One concise record may cover related concerns if scope remains clear.

## Constraints

A copied aid, local deviation or accepted gap does not change upstream obligations or establish conformance. Keep review, approval, execution and publication distinct.

## Non-Goals

No universal JSON schema, extra ontology class, large dossier or approval for ordinary permitted implementation choices.

## Related Artifacts

- [Compact counting-project record](../examples/compact-adoption-record.md)

- [Adoption routes](../docs/Authoritative/Canon/Adoption/README.md)
- [Approval policy](../docs/Authoritative/Identity/approval-and-deviation-policy.md)
