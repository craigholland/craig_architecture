---
id: craig-architecture-docs-authoritative-canon-ci-check-selection-and-execution
title: Check Selection and Execution
summary: Explains explicit profiles, context, applicability and honest aggregate outcomes.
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
- ci
- core-guidance
related:
- automation-and-trust.md
- ../Planning/assembled-review-and-handoff.md
- ../Verification/scope-and-negative-paths.md
supersedes: []
---

# Check Selection and Execution

## Purpose

Explains explicit profiles, context, applicability and honest aggregate outcomes.

## Scope

Practical explanation under the approved core and actual project assignment. Select mechanisms proportionately; additional profile or provider choices do not become universal obligations.

## Binding Decisions

Find actual check definitions and the affected behavior/contracts. When a project adopts a manifest, select the declared scope/profile and applicable conditions; record check IDs, commands, cwd, prerequisites, environment/tool versions where relevant, inputs and results. Do not replace an unclear manifest with commands recalled from another project. Resolve its actual owner or state the gap.

Distinguish required, conditional and optional work. Evaluate conditional applicability with evidence; a path filter is a selection heuristic rather than proof of all affected contracts. Parent/consumer checks and moves/deletions may matter even when the nearest file or selected diff is small. Empty selection, zero discovered steps, unavailable roots and ignored patterns need explicit interpretation.

| Outcome | Meaning |
| --- | --- |
| Pass | The named check actually ran successfully under its declared conditions. |
| Fail | The named execution observed failure. |
| Blocked | A prerequisite/capability/authority condition prevented adequate execution. |
| Skipped | The check did not run, with explicit applicability/disposition rationale. |

Define aggregate rules in the chosen profile; do not count required skipped/blocked work as a pass. Record UTC timing or suitable ordering, actual exit/status, useful output/artifacts and proof limits. Sanitized retained output must not contradict execution results.

Before running code, assess actual command source, working directory, environment, credential/effect scope and assignment. A manifest or Markdown fence can contain executable code; presence in a document grants no special trust. Rerun relevant selected work when a material input changes. Assembled-task scope remains larger than the last commit.

## Constraints

The approved core and applicable rule/operation owners govern. Evidence, role names, available tools and example formats do not grant approval or consequential operations. Use actual current project inputs and preserve existing compatible authorization.

## Non-Goals

No universal role roster, evidence format, runtime, provider, branch ladder, language framework, or automatic publication.

## Related Artifacts

- [Automation trust](automation-and-trust.md)
- [Assembled handoff](../Planning/assembled-review-and-handoff.md)
- [Verification scope](../Verification/scope-and-negative-paths.md)
