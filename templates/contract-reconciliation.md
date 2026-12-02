---
id: craig-architecture-contract-reconciliation-aid
title: Local Contract Reconciliation Aid
summary: Offers a short decision record for current facts, inherited rules, affected
  consumers, checks, and unresolved authority.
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
- local-contracts
- authoring-aid
related:
- ../docs/Authoritative/Canon/Architecture/LocalContracts/reconciliation-and-authority.md
- local-contract.md
- ../examples/local-contract-reconciliation.md
supersedes: []
---

# Local Contract Reconciliation Aid

## Purpose

Help a contributor maintain a current contract without generating boilerplate or treating every source edit as a standards decision.

## Scope

A content aid for [contract reconciliation](../docs/Authoritative/Canon/Architecture/LocalContracts/reconciliation-and-authority.md). Use an existing change/handoff or owning document where practical. This is not a native template, additional metadata axis, or mandatory per-file report.

## Binding Decisions

### Smallest useful decision

| Concern | Applicable detail |
| --- | --- |
| Scope/owner | Changed paths, parent/child coverage, governing rule, and important consumers. |
| Actual change | Current fact, public behavior, dependency, check, or responsibility affected. |
| Review outcome | Existing meaning remains accurate; reconcile facts/sections; repair drift; or identify an owning decision/deviation. |
| Section reconciliation | Whole affected section reviewed; stale statements rewritten/moved/removed; unresolved limitations kept separate from completed history. |
| Cross-owner effect | Callers, adapters, composition, data/error/freshness assumptions, and relevant checks. |
| Evidence/limits | Actual input state, commands/results, reviewed unchanged guidance, omitted checks, and pending decision with its owner. |

Do not create an edit merely to satisfy a changed-file heuristic. If the contract remains accurate, record that review in the normal evidence/handoff surface. If implementation violates a rule, preserve the rule while fixing or escalating the concrete mismatch.

## Constraints

Existing compatible authorization remains usable. A missing decision blocks its dependent action, not independent work. A local contract, timestamp, or check cannot grant itself authority to weaken an inherited requirement.

## Non-Goals

No new review schema, repeated approval for covered work, completion log in known gaps, or extra document version field is introduced.

## Related Artifacts

- [Reconciliation guidance](../docs/Authoritative/Canon/Architecture/LocalContracts/reconciliation-and-authority.md)
- [Contract authoring aid](local-contract.md)
- [Worked reconciliation cases](../examples/local-contract-reconciliation.md)
