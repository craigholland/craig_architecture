---
id: craig-architecture-templates-architecture-discovery
title: Architecture Discovery and Assessment Aid
summary: Supports objective-specific inspection and bounded architecture decisions
  without prescribing a machine packet.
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
- planning
- authoring-aid
related:
- ../docs/Authoritative/Canon/Planning/grounded-discovery.md
- ../docs/Authoritative/Canon/Planning/architecture-assessment.md
- ../examples/grounded-capability-change.md
supersedes: []
---

# Architecture Discovery and Assessment Aid

## Purpose

Support concrete planning with an inspectable record that is only as large as the work needs.

## Scope

Optional content aid under the selected guide revision. This is not a native ontology template, universal schema, or additional approval process. A resulting project document uses its actual ontology class/template.

## Binding Decisions

### Investigation context

- Objective and next decision/decomposition scale: …
- Applicable requirements and their concrete implications: …
- Objective terms/synonyms; likely owners, lanes, seams, and search strategy: …
- Relevant state/revision/environment and material assumptions: …

| Inspected surface/reference | Why relevant / observed finding | Implication for planned work |
| --- | --- | --- |
| … | … | … |

Identify meaningful exclusions and rationale. Inspect applicable requirements/contracts, implementation/consumers, configuration/composition, tests/fixtures, generated sources, and existing work. Distinguish searched leads from opened/inspected evidence.

### Proposed architecture direction

- Reuse, modify, extend, leave unchanged: named owners/surfaces and why: …
- Any proposed new owner/seam, consumer, alternatives, and rationale: …
- Plausible duplicate abstractions/state or forbidden coupling to avoid: …
- Dependencies/base work, integration owner, evidence needs, hotspots: …
- Confidence for the next decision, remaining risks, stop conditions, owner decisions needed: …

Keep observed fact, inference, proposed design, and actual executed verification distinct. Refresh affected conclusions when inputs materially change. A small combined note is valid when it supplies the needed meaning.

## Constraints

Use actual sources, findings, authority, and checks. Omit inapplicable fields or combine concerns when their meaning remains clear. A placeholder is not evidence or approval.

## Non-Goals

No required release scaffold, work hierarchy, fixed field names, runtime assets, or publication action.

## Related Artifacts

- [Discovery](../docs/Authoritative/Canon/Planning/grounded-discovery.md)
- [Assessment](../docs/Authoritative/Canon/Planning/architecture-assessment.md)
- [Worked discovery](../examples/grounded-capability-change.md)
