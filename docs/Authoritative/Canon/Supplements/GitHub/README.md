---
id: craig-architecture-docs-authoritative-canon-supplements-github-readme
title: GitHub Repository Operation Mapping
summary: Explains App scope, PR operations, rules/protection and audit without claiming
  configured enforcement.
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
- supplements-github
- core-guidance
related:
- ../../RepoManagement/README.md
- ../../RepoManagement/audit-and-delivery.md
- ../../../../../examples/repository-operation-handoff.md
supersedes: []
---

# GitHub Repository Operation Mapping

## Purpose

Explains App scope, PR operations, rules/protection and audit without claiming configured enforcement.

## Scope

Practical explanation under the approved core and actual project assignment. Select mechanisms proportionately; additional profile or provider choices do not become universal obligations.

## Binding Decisions

GitHub is a provider binding, not the portable authority model. Map the actual repository, acting account/App installation, permitted operations, targets, review/check conditions and known bypasses to [operation authority](../../RepoManagement/operation-authority.md).

A GitHub App can provide a stable machine identity with explicit installation/repository reach and permissions. Installation tokens are constrained by granted reach/permissions and can be narrowed where the provider supports it; short-lived/revocable access can reduce exposure. Do not hard-code token length/format or copy token payloads into records. An App is an option, not a compulsory one-per-role topology.

PR conversation comments, inline/formal review submissions, title/label/assignment/target changes, merge execution and branch pushes are different actions even when they appear on one screen. Review participation is not merge authority. Link an inline finding to its assessed revision/location and provide a coherent overall outcome when useful.

Branch protection/rulesets can support required checks/reviews and restricted ref updates. Inspect the effective configuration, repository/account capabilities, matched targets and bypass/administrator behavior before claiming enforcement. A document naming intended protections does not configure them. A required status check must correspond to the right producer/context and current subject; a green unrelated check is insufficient.

Provider-visible actor, commit author/committer and runtime worker can differ. Record the principal that actually performed the operation and the governing authorization separately from transient session metadata. This guide configures no App, token, ruleset, webhook or hosted workflow and makes no claim about this repository's uninspected administrative settings.

## Constraints

The approved core and applicable rule/operation owners govern. Evidence, role names, available tools and example formats do not grant approval or consequential operations. Use actual current project inputs and preserve existing compatible authorization.

## Non-Goals

No universal role roster, evidence format, runtime, provider, branch ladder, language framework, or automatic publication.

## Related Artifacts

- [Portable routes](../../RepoManagement/README.md)
- [Audit](../../RepoManagement/audit-and-delivery.md)
- [Worked operation case](../../../../../examples/repository-operation-handoff.md)
