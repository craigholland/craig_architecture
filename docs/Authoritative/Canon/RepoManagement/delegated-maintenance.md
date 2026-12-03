---
id: craig-architecture-docs-authoritative-canon-repomanagement-delegated-maintenance
title: Bounded Repository Maintenance
summary: Explains usable delegation, scope changes and review/publication boundaries
  for routine maintenance.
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
- repomanagement
- core-guidance
related:
- ../../Identity/approval-and-deviation-policy.md
- ../AgenticDevelopment/contributor-authority.md
- ../../../../examples/repository-operation-handoff.md
supersedes: []
---

# Bounded Repository Maintenance

## Purpose

Explains usable delegation, scope changes and review/publication boundaries for routine maintenance.

## Scope

For those granting or using bounded repository maintenance authority. Apply the project's assignment and the [operation authority owner](operation-authority.md) when a change crosses that boundary.

## Binding Decisions

A maintenance assignment identifies its holder, covered changes, target surfaces, operations, constraints, required evidence and limits. It can cover many routine compatible actions without requesting permission for each edit. A role label or a convenient credential is not such a delegation.

Classify change by effect: correcting a factual link differs from weakening an invariant, changing required checks, altering an approval boundary or updating a hosted workflow's execution powers. Prepare the concrete reviewed result and affected scope before routing a genuinely new reserved decision. Independent authorized work can continue while a dependent action waits.

Review findings and repair remain within their actual assignments. Author self-checks do not appoint a reviewer; creating a draft review request is distinct from publishing it. A technical review and content approval do not implicitly authorize push/merge/tag/deploy.

For repeated automated maintenance, bind input trust, selection, allowed targets, evidence, effective permissions, race/loop handling and rollback/operator response. A generated change should retain its actual source/maintenance owner. Use [materialization guidance](../AgenticDevelopment/bindings-and-materialization.md) for generated runtime assets rather than make the bot its own authority.

## Constraints

Keep routine work within the assigned operations, targets and limits. An authorization to repair or review does not, by itself, authorize publication.

## Non-Goals

No required review bot, automated writeback or open-ended maintenance grant.

## Related Artifacts

- [Approval owner](../../Identity/approval-and-deviation-policy.md)
- [Contributor authority](../AgenticDevelopment/contributor-authority.md)
- [Worked operation case](../../../../examples/repository-operation-handoff.md)
