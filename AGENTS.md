---
id: craig-architecture-contributor-entry
title: Contributor Entry
summary: Routes agents to scoped authority, working contracts, and actual repository checks.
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
- contributors
- navigation
- project-binding
related:
- README.md
- __ai__.md
- docs/README.md
- tools/README.md
supersedes: []
---

# Contributor Entry

## Purpose

Help contributors perform authorized work with a small, relevant reading set.

## Scope

Work in this repository. Adopting projects establish their own contributor entry points.

## Binding Decisions

1. Read [repository purpose](README.md), the [root contract](__ai__.md), and the task route in [documentation navigation](docs/README.md). Read the nearest child contract for files being changed.
2. Follow the local ontology and governing decisions linked by that route. Inspect actual files before planning edits. Keep authoring research outside reader-facing architectural explanations.
3. Work within the approved task. Existing authorization covers routine actions within that scope. Record genuine unresolved decisions; continue independent authorized work while dependent questions are resolved.
4. Reconcile affected contract sections when responsibilities, dependencies, public surfaces, or checks change. Preserve each rule's owning authority.
5. Run the [repository checks](tools/README.md) before handoff. Explain actual failures, skipped checks, and verification limits. Regenerate the catalog after indexed metadata changes.

## Constraints

Craig owns reserved architectural decisions. The [approval policy](docs/Authoritative/Identity/approval-and-deviation-policy.md) governs changes in meaning. Plan execution authorizes implementation work; publication and activation of new normative prescriptions follow their own authority boundaries. Author checks are distinct from independent review.

## Non-Goals

This entry point does not duplicate the canon or grant delegation, merge, or publication authority.

## Related Artifacts

- [Maintainer routes](docs/Planning/maintainer-entry.md)

- [Root contract](__ai__.md)
- [Task routes](docs/README.md)
- [Checks](tools/README.md)
