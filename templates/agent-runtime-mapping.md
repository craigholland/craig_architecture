---
id: craig-architecture-templates-agent-runtime-mapping
title: Agent Runtime Mapping Aid
summary: Supports source-to-projection ownership, maintenance choices, discovery,
  and validation.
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
- authoring-aid
related:
- ../docs/Authoritative/Canon/AgenticDevelopment/bindings-and-materialization.md
- ../docs/Authoritative/Canon/AgenticDevelopment/traceability-drift-and-validation.md
- ../examples/runtime-projection-and-drift.md
supersedes: []
---

# Agent Runtime Mapping Aid

## Purpose

Help write a bounded, usable record without creating an extra approval process.

## Scope

Optional content aid under the selected guide revision. This is not a native ontology template or a required machine schema. If made into a project document, use its applicable ontology class and content template.

## Binding Decisions

### Binding context

- Project/runtime scope, selected guide revision, accountable owner: …
- Selected concepts and project choices (actual roles, artifacts, authority): …
- Entry/index and required versus optional assets: …

| Runtime surface / family | Semantic owner and binding inputs | Template/renderer when used | Maintenance strategy / durable edit path | Check and proof limit |
| --- | --- | --- | --- | --- |
| … | … | … | … | … |

For generated surfaces, identify actual inputs and regeneration mechanism. For mixed ownership, specify regions, preservation behavior, and tests; if unavailable, record that gap instead of assuming safety. Distinguish copied, adapted, and derived content. Keep notices, references, and real maintenance ownership consistent.

### Change review

Which input or meaning changed? Which consumers are affected? Does the proposed action fit existing authorization? Change the actual owning layer, reconcile dependent assets, check syntax/reference/generation where available, and inspect semantic alignment. Record live discovery/execution observations only when they occurred; otherwise state they remain unverified.

## Constraints

Use actual assignments, artifacts, checks, and authority. Omit irrelevant fields or combine them when meaning remains inspectable. Placeholders and example observations are not evidence.

## Non-Goals

No automatic execution, delegation, transmission, approval, or publication authority.

## Related Artifacts

- [Materialization](../docs/Authoritative/Canon/AgenticDevelopment/bindings-and-materialization.md)
- [Drift/validation](../docs/Authoritative/Canon/AgenticDevelopment/traceability-drift-and-validation.md)
- [Worked mapping](../examples/runtime-projection-and-drift.md)
