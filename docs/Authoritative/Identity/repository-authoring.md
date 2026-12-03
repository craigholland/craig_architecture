---
id: craig-architecture-repository-authoring
title: Repository Authoring and Validation
summary: Binds this repository to its authoring workflow, documentation tools, catalog
  format, and source ledger checks.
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
- authoring
- verification
- catalog
- project-binding
related:
- ../../../AGENTS.md
- ../../README.md
- ../Canon/Ontology/README.md
- approval-and-deviation-policy.md
- ../../Planning/initial-release-buildout.md
- ../../../tools/README.md
- ../../Reviews/local-contract-source-reconciliation.md
supersedes: []
---

# Repository Authoring and Validation

## Purpose

Make the approved documentation buildout practical to execute and verify in this repository.

## Scope

This repository's files and tooling. These choices do not impose a toolchain, catalog format, contract layout, or dependency on adopting projects.

## Binding Decisions

### Authority and drafting

The approved [buildout plan](../../Planning/initial-release-buildout.md) is active execution intent. Its approval authorizes the buildout work and proposed organization. The [approval policy](approval-and-deviation-policy.md) continues to govern new normative meaning and publication.

Explanations of approved core obligations identify their normative owner. Additional requirements remain proposals in `planning` artifacts until approved. Keep assessments in `reviews`; a passing checker is structural evidence. Changing class or status cannot manufacture architectural approval.

### Authoring workflow

Find the topic owner through [task routes](../../README.md). Read its governing decision, local contract, and actual neighboring artifacts. Make a bounded change, reconcile affected contract sections, run checks, and hand off with actual scope and remaining decisions. Routine authorized work proceeds without repeated approval requests.

Required reader explanations, rationale, definitions, and examples belong here. Keep provenance in maintainer planning/research records, outside consumer routes. The [maintainer entry](../../Planning/maintainer-entry.md) links current execution records, preservation evidence and repository checks without making them adopter prerequisites.

### Local document binding

Use the [ontology](../Canon/Ontology/Documentation-Ontology.md) and [templates](../Canon/Ontology/README.md). This repository uses lowercase kebab-case document IDs, the declared metadata fields, ISO dates, and prescribed class body sections. For ordinary documents, class-bearing regions are the immediate `docs/Authoritative`, `docs/Planning`, `docs/Reviews`, `docs/Exploratory`, and `docs/Releases` subtrees. Deeper topic names, such as `docs/Authoritative/Canon/Planning`, retain that regional class. This is a repository placement/checker binding; ontology meaning remains semantic. Native ontology templates retain their own metadata.

Local `__ai__.md` files use the authoritative content template. Their `Purpose` and `Scope` describe the owned surface. Under `Binding Decisions`, use `Architectural Rules`, `Allowed Dependencies`, `Public API / Key Exports`, `File Index`, `Known Gaps / Future-State Notes`, `Cross-Folder Contracts`, `Verification Contract`, and `Verification Evidence` as third-level headings. This is this repository's layout binding, preserving the ontology's body structure.

The root contract covers tracked project files except generated environments/caches. Documentation and tools contracts refine their own subtrees. A parent contract suffices for a coherent area.

### Runnable checks

The [tool instructions](../../../tools/README.md) give setup and commands. Use Python 3.10 or newer with the pinned development requirements in `tools/requirements.txt`. The ignored `.venv` is documentation tooling, not a consumer runtime framework.

Run document checks, source-ledger checks, illustrative packet/schema checks, adoption checks, and checker regression tests. Document checks include catalog freshness. Regenerate the catalog after indexed metadata changes. No checker executes Markdown instructions.

### Native artifacts

The [consumer catalog contract](../Canon/Adoption/catalog-and-resolution.md) owns `craig-architecture-catalog-v1`; metadata/native headers remain the one source of truth. The [profile directory](../../../profiles/README.md) and [snapshot guide](../Canon/Adoption/consumer-snapshots.md) govern the new candidate/diagnostic formats. These do not add ontology axes or assign a release. Core activation follows the separately recorded approved selection/version policy. The explicit exporter writes only a new chosen diagnostic directory; normal check/verify operations remain read-only.

The source-disposition ledger uses its declared format and allowed dispositions. `destinations` and `review_evidence` are repository-root-relative paths. Completed dispositions require rationale and supporting assessment. Incorporation, revision, split, supersession, and example dispositions identify actual destinations. These coverage records are separate from consumer navigation. Ledger checks inspect structure and local references; upstream identity verification is recorded separately.

An optional `package_assessments` mapping records partial work using work-package IDs from the governing plan. Each assessment has `state`, `notes`, and optional local `destinations` and `review_evidence` lists. `covered` requires actual destinations and evidence for that source portion; `routed` requires evidence identifying another discipline/decision owner or an explicitly excluded source-specific remainder; `pending` records unfinished work. These are native coverage states, not new document ontology axes. Final bounded uptake/exclusion is authoring treatment, separate from any still-pending standards adoption. A pending package prevents a completed whole-source disposition. Keep the source `unassessed` until its final treatment is complete; covering one portion does not complete a whole package or grant approval.

Example evidence schemas govern only their explicitly marked example packets; `tools/check_examples.py` supplies read-only schema and selected cross-record consistency checks. Optional Python fixture code/packaging has a separate tested scope. Neither creates a universal profile.

Review artifacts may govern native checked-input manifests and controlled-copy observations. The local-contract assessment owns its observation record: candidate paths/contract chains from an author scope review, actual probe inputs/results, and declared limits. These are evidence artifacts, not ontology axes, automated glob evaluation, or additional adopter requirements.

## Constraints

The checker uses PyYAML's safe YAML 1.1 loader with duplicate mapping keys rejected, including duplicates introduced by merge expansion. Unknown metadata axes are reported for explicit disposition. Unsafe custom constructors and embedded verification commands are never executed.

Markdown checks support fenced code, ATX headings, inline links/images, reference definitions and explicit reference uses, and local heading/HTML-ID fragments. Optional external provenance in non-authoritative records is syntax-only; internal references are checked. Online availability, arbitrary Markdown extensions, semantic correctness, contract glob execution, complete source fidelity, and architectural approval remain outside the proof. Authoritative documents and template artifacts use local references and avoid historical source-project framing.

## Non-Goals

These bindings do not define universal adopter schemas, introduce ontology axes, appoint reviewers, or establish a release version or publication destination.

## Related Artifacts

- [Task routes](../../README.md)
- [Root contract](../../../__ai__.md)
- [Documentation contract](../../__ai__.md)
- [Tool contract](../../../tools/__ai__.md)
- [Tool usage](../../../tools/README.md)
- [Approval policy](approval-and-deviation-policy.md)
