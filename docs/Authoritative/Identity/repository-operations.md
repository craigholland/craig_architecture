---
id: craig-architecture-docs-authoritative-identity-repository-operations
title: Repository Operational Binding
summary: Records current repository operation scope without inventing principals or
  provider enforcement.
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
- project-binding
- repo-management
related:
- approval-and-deviation-policy.md
- ../Canon/RepoManagement/operation-authority.md
- ../../../__ai__.md
supersedes: []
---

# Repository Operational Binding

## Purpose

Bind portable operation distinctions to this documentation repository.

## Scope

Current standards buildout and separately authorized publication actions. The approval policy owns standards authority.

## Binding Decisions

Craig remains standards Owner. The approved buildout authorizes Codex to author/reconcile documentation, maintain scoped repository tooling/bindings, run checks and create local commits. Each explicitly requested push authorizes that bounded source publication; it does not establish a standing merge/tag/release/administration grant.

The [DACE execution record](../../Planning/dace-g2-execution.md) records a separate, temporary delegation to Codex for DACE-only dispatch, technical review and revisions, and merging passing DACE PRs at their exact reviewed heads. The merge authority ends when DACE is complete. Craig retains reserved changes to architectural meaning, physical moves, release/version and deployment; the delegation does not cover unrelated work or administration.

The `origin` remote identifies GitHub repository `craigholland/craig_architecture`; the integration branch is `main`. Repository credentials are supplied by the host; their secret values, authenticated principal identity, App topology and effective permission scopes are not established by this document. Commit identity alone does not prove the push principal.

Use actual local checks and source/input state before handoff. Verify remote ref identity after an authorized push. Standards content approval, source push, formal versioned release, tag, deployment, provider configuration and hosted CI setup remain separate actions with their own actual authority.

No independent reviewer, mandatory PR ladder, protected-branch guarantee, GitHub App principal, hosted workflow or release label is established here. Record actual future selections through their eligible owner and reconcile this binding.

## Constraints

Existing scoped authorization remains usable. This binding neither revokes a user-authorized operation nor grants future publication or administrative actions.

## Non-Goals

No credential payloads, App installation, ruleset mutation, retrofits or formal release.

## Related Artifacts

- [Approval policy](approval-and-deviation-policy.md)
- [Operation owner](../Canon/RepoManagement/operation-authority.md)
- [Repository contract](../../../__ai__.md)
