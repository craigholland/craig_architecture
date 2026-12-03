---
id: craig-architecture-docs-authoritative-canon-ci-automation-and-trust
title: Automation Selection, Execution and Writeback Trust
summary: Distinguishes structural automation, real verification and authority to mutate
  evidence.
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
- ../Architecture/LocalContracts/verification-and-trust.md
- ../RepoManagement/operation-authority.md
- check-selection-and-execution.md
supersedes: []
---

# Automation Selection, Execution and Writeback Trust

## Purpose

Distinguishes structural automation, real verification and authority to mutate evidence.

## Scope

Practical explanation under the approved core and actual project assignment. Select mechanisms proportionately; additional profile or provider choices do not become universal obligations.

## Binding Decisions

A document checker can recognize schema/sections/references while accepting an unavailable command or semantically false claim. A timestamp helper can update metadata without running any verification. Treat those results as separate observations. [Local-contract trust](../Architecture/LocalContracts/verification-and-trust.md) owns the folder-contract explanation.

An affected-check runner needs an explicit root, selection basis, inherited/consumer scope, actual command extraction format, cwd/setup and result handling. Failures to discover work are not default success. Do not execute arbitrary changed Markdown, generated instructions or untrusted contribution code with privileged credentials merely because a parser recognizes them.

Static dependency/import checks cover their configured syntax and roots, not every dynamic import, plugin, transitive effect or runtime lookup. Hosted workflows need their actual trigger, target revision, credential permissions and trust context assessed. A provider configuration file is not proof a job ran or the intended policy was enforced.

If an updater commits/pushes evidence or metadata, bind its operation/target authority and causal relationship to successful checks. A writeback step that has no verified predecessor cannot truthfully stamp “all checks passed.” Inspect loops, stale input, races and resulting head changes. The current repository checker remains read-only except explicit catalog generation; the example checker executes no command strings from packets.

## Constraints

The approved core and applicable rule/operation owners govern. Evidence, role names, available tools and example formats do not grant approval or consequential operations. Use actual current project inputs and preserve existing compatible authorization.

## Non-Goals

No universal role roster, evidence format, runtime, provider, branch ladder, language framework, or automatic publication.

## Related Artifacts

- [Local contracts](../Architecture/LocalContracts/verification-and-trust.md)
- [Operation authority](../RepoManagement/operation-authority.md)
- [Check selection](check-selection-and-execution.md)
