---
id: craig-architecture-docs-authoritative-canon-adoption-consumer-snapshots
title: Research-Free Consumer Snapshots
summary: Exercise local closure and an example binding against a real committed snapshot.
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
- adoption
- navigation
related:
- README.md
- ../../Identity/core-profile-obligations.md
- ../../Identity/approval-and-deviation-policy.md
- ../../../../tools/README.md
supersedes: []
---

# Research-Free Consumer Snapshots

## Purpose

Exercise local closure and an example binding against a real committed snapshot.

## Scope

Application guidance under the approved [core obligations](../../Identity/core-profile-obligations.md) and [approval policy](../../Identity/approval-and-deviation-policy.md). These decisions retain requirement ownership. The approved selection/version policy governs core activation and compatibility; release assignment and publication remain separately scoped.

## Binding Decisions

The diagnostic exporter in [tool usage](../../../../tools/README.md) reads only a full commit already available in the local Git object database. It performs no fetch and executes no document commands. It copies selected guide bytes, native ontology templates, optional aids/examples, the selected core profile and checker implementation. It omits maintainer plans/reviews/research, contributor bindings and the source ledger. A derived catalog covers only the supplied documents.

The generated `snapshot-manifest.json` records the actual source commit and a SHA-256 for every copied or derived file, with source/derived origin distinguished. The wrapper creates an illustrative project binding to that snapshot. A clean diagnostic output is not a tagged release, published package, approval authentication, independent review or agent adherence trial.

The native `craig-architecture-diagnostic-snapshot-v1` object contains `source_commit`, null `collection_version`, false `is_release`, and `files` rows with relative `path`, `origin` (`source` or `derived-catalog`), byte count and SHA-256. The manifest excludes itself to avoid a circular digest. Verification checks inventory and internal integrity; offline hashes alone do not authenticate the claimed source repository or approve its contents. The exporter establishes its observed source through the local Git tree. The implementation's explicit selection is the diagnostic distribution boundary, not a new obligation profile.

The wrapper's native `craig-architecture-binding-example-v1` object carries `is_example`, source repository/commit, collection version, profile/lifecycle, `conformance: not_claimed`, scope/exclusions, an illustrative accountable owner and seventeen obligation records. Each has a handle, rationale and `planned`, `gap` or conditional `not_applicable` state. Generation claims no satisfied obligation; universal concerns cannot be inapplicable. This example format is not required for downstream adoption records.

The selection fails closed when guide links or metadata require an omitted artifact. Source Markdown is not rewritten to hide that dependency. Consumer checks operate entirely on supplied content. The example has a small integer-count function, source-area contract and explicit gap/applicability records. It claims no conformance; the profile is active while no collection version is assigned. Its `spec/` copy is derived from the immutable source, not an alternative requirement owner.

When a selection/version changes, update the binding and tooling deliberately against that revision rather than silently change adopted semantics. Preserve checksum verification, local references and the example's proof limits. Offline documentation meaning is independent of the Python development dependencies needed to execute the optional checker.

## Constraints

Use the exact adopted revision and actual scope. A catalog, example, passing checker, or draft profile does not establish approval or conformance.

## Non-Goals

No mandatory language, model hierarchy, framework, provider, document-per-directory layout, or adoption of every catalog entry.

## Related Artifacts

- [Adoption routes](README.md)
- [Core obligations](../../Identity/core-profile-obligations.md)
- [Approval policy](../../Identity/approval-and-deviation-policy.md)
