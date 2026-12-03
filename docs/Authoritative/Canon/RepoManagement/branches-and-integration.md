---
id: craig-architecture-docs-authoritative-canon-repomanagement-branches-and-integration
title: Branches, Targets and Integration Decisions
summary: Explains source/target meaning, review state, current deltas and separate
  merge authority.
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
- operation-authority.md
- ../Verification/evidence-and-freshness.md
- ../Planning/decomposition-and-sequencing.md
supersedes: []
---

# Branches, Targets and Integration Decisions

## Purpose

Explains source/target meaning, review state, current deltas and separate merge authority.

## Scope

Practical explanation under the approved core and actual project assignment. Select mechanisms proportionately; additional profile or provider choices do not become universal obligations.

## Binding Decisions

Describe the actual source revision/ref, target revision/ref, intended integration scope, applicable gates and eligible executor. A project may classify refs by task, capability, integration or release meaning; exact names and a release/epic/story/task ladder are optional bindings.

Direct push and reviewed integration are distinct operations, although both ultimately update refs. Opening a PR, commenting, formally reviewing, changing its target, merging it and releasing a tag require their actual operation scopes. A passing check or author approval does not grant a merge.

Before a consequential action, confirm the current target and relevant delta, not only an old branch name. Preserve other contributors' work through the project's chosen refresh/integration mechanism. If conflicts, unexpected deletions, changed contracts or a later head alter the reviewed scope, assess the affected review/verification and authority. This guide does not prescribe automatic rebase, force push or merge merely to “sync.”

Branch protections/rulesets may support required review/checks, restricted updates and controlled bypass. Their real configuration, coverage, available provider capability and exceptions determine enforcement. Prose naming a protected branch does not establish it is protected.

Make explicit overrides visible: eligible actor, target/revision, reason, scope, evidence and recovery expectation. An emergency exception remains bounded; it does not silently change the normal policy or become a universal bypass right.

## Constraints

The approved core and applicable rule/operation owners govern. Evidence, role names, available tools and example formats do not grant approval or consequential operations. Use actual current project inputs and preserve existing compatible authorization.

## Non-Goals

No universal role roster, evidence format, runtime, provider, branch ladder, language framework, or automatic publication.

## Related Artifacts

- [Operation owner](operation-authority.md)
- [Freshness](../Verification/evidence-and-freshness.md)
- [Planning integration](../Planning/decomposition-and-sequencing.md)
