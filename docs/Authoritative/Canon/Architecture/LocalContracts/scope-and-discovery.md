---
id: craig-architecture-local-contract-scope-and-discovery
title: Contract Scope, Inheritance, and Discovery
summary: Explains coherent parent coverage, child refinement, exclusions, moves, conflicts,
  and small reading routes.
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
- governance
- core-guidance
related:
- ../../../Identity/core-profile-obligations.md
- ../../../Identity/approval-and-deviation-policy.md
- local-contracts.md
- README.md
- reconciliation-and-authority.md
- ../../../../../examples/local-contract-subtree.md
supersedes: []
---

# Contract Scope, Inheritance, and Discovery

## Purpose

Let a contributor determine which local guidance applies before changing an owned area.

## Scope

Use when locating, creating, moving, splitting, or consolidating local contracts. The [core](../../../Identity/core-profile-obligations.md) requires discoverable coverage and current ownership; it permits a parent contract for a coherent subtree.

## Binding Decisions

### Resolve coverage and authority together

Begin with the project's contributor entry and governing binding. Follow contracts from the applicable parent scope to the target area, including the nearest child refinement. Read the relevant topic owner and actual files; avoid rereading unrelated subtrees. A host's instruction-discovery behavior and the project's architectural contract chain can be different mechanisms, so make the project's reading route explicit.

A contract describes included paths, exclusions, child ownership, and its responsibilities. Proximity is a discovery aid, not proof of applicability: a nearby file can exclude the target or govern only a different concern. A selective file index helps orientation but is not an exhaustive coverage map.

More local guidance can refine compatible details or impose a permitted stronger constraint. It cannot grant itself authority to contradict an inherited requirement. Identify the conflicting rule, affected scope, and its owner; continue independent compatible work while the dependent decision is resolved. A local exception note does not itself change the upstream rule or establish conformance.

### Choose useful granularity

Use a parent when the subtree shares responsibilities, dependency rules, and verification. Add a child when a contributor needs materially different guidance or a distinct owner. An empty directory or another file extension does not automatically need another contract.

If a contract becomes a broad exception list, inspect cohesion: splitting the code/artifact area, relocating a rule, or linking a shared procedure may help more than adding boilerplate. Keep responsibility ownership separate from physical directories and deployment units.

### Handle changes to the ownership tree

For a new path, determine its real parent coverage before adding an owner file. For a move/rename, inspect source and destination scopes, imports, public references, consumers, and checks; guidance may change even if behavior does not. For deletion, reconcile stale exports/links and any coverage that depended on the removed contract.

Changed-path tooling can assist, but its diff range, rename/deletion handling, exclusions, suffix filters, and inherited checks determine what it actually sees. A nearest-ancestor lookup alone need not evaluate declared glob scope, detect semantic conflict, or select every relevant parent/consumer check.

### Make gaps actionable

If coverage is genuinely missing or ambiguous, identify the relevant owner and the smallest useful contract/binding needed for the task. Keep an unmet core obligation visible rather than treating absence as unlimited freedom. Existing compatible authorization remains usable; discovery does not create a new permission request for ordinary work.

## Constraints

Patterns have meaning only under a declared interpretation; specify path root, case/symlink/generated-file treatment where automation relies on them. No specific glob engine or machine coverage algorithm is required by this guide.

## Non-Goals

No owner file in every directory, mandatory path registry, universal glob syntax, or automatic precedence from a newer date is introduced.

## Related Artifacts

- [Task routes](README.md)
- [Reconciliation](reconciliation-and-authority.md)
- [Illustrative subtree example](../../../../../examples/local-contract-subtree.md)
