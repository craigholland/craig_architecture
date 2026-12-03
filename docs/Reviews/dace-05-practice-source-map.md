---
id: craig-architecture-dace-05-practice-source-map
title: DACE-05 Practice Recovery and Change Map
summary: Record the scoped source-to-practice decisions and diagnostic verification boundaries.
doc_class: reviews
template_refs:
  metadata: base_metadata@1.0.0
  content: general_content@1.0.0
status: active
created: 2026-12-03
last_reviewed: 2026-12-03
owners: [craig-holland]
tags: [dace, source-recovery, practices]
related:
- dace-07-consolidation-analysis.md
- ../Authoritative/Canon/Adoption/README.md
- ../../examples/local-contract-diagnostics/README.md
- ../../examples/review-and-rework.md
supersedes: []
---

# DACE-05 Practice Recovery and Change Map

## Context

Scoped author record for [Issue #13](https://github.com/craigholland/craig_architecture/issues/13). The separate branch began at `2d88ca72c5a68d79ebf4ce13c5f90143bab6be6a` and was aligned to main `271306a7506751058c45017c16aace9b8c69ddd9` after PR #27 merged without overlapping paths. Source path/range evidence is under the pinned `oldcoots` commit `f64f8b75f266e39f1b57bcffd666a99bf7600391` and prefix `docs/Authoritative/Canon/`. Blob IDs were checked against that Git tree. The [source checkpoint](https://github.com/craigholland/craig_architecture/issues/6#issuecomment-7392896252) records the independent provenance and corresponding source identities. Consumer guidance does not depend on those files.

## Content

| Recovery | Exact source paths, Git blobs and relevant lines | Destination and disposition |
| --- | --- | --- |
| H09 optional diagnostics | `Architecture/example_ci_scripts/python/check_ai_docs.py` `68042d860472fa4e6b1b8f0d601c2a8abd08d18f` 139–169, 184–226, 299–335; `ai_verify_contracts.py` `ccd9c702d7448f73425fb4161051044064e95843` 89–161, 180–203; `check_import_boundaries.py` `3cac862a6e5a37cfc412e7d9c8fe28407d6afd80` 34–92, 103–176 (same directory). | [Diagnostics](../../examples/local-contract-diagnostics/README.md) recover before/after nearest candidates, a stamp-only warning, and configured static import targets. Explicit changes replace Git inference; scope/overlap review replaces nearest-file authority. No executor, Markdown shell step, timestamp writeback or required gate. The root contract's **Verification Contract** names only the conditional example tests. |
| H10 delivery | `Architecture/Craig-Architecture-Planning-And-Decomposition.md` `60e3af8b9b08741faaa03893ab859ae313a9a712` 186–238; `AgenticDevelopment/Workflows/Recipes/worker-task-sliced-implementation.yaml` `44a2f2864c1d4aca3009246dd0e7f67e42293a55` 75–274. | [Single-contributor recipe](../../examples/single-contributor-workflow.md#optional-feature-pr-delivery) translates intake, optional slices, the authorized early draft after a coherent first slice, assembled checks before readiness, review/rework and bounded return. The draft labels incomplete and unverified work without creating a separate review boundary. No mandatory branch ladder, executing recipe, roster or hosted provider. |
| H11 recovery and findings | `AgenticDevelopment/Skills/recovery-triage.md` `e4dc28ced06a0a77be4987b4b4c9fa4aff71bd03` 49–100; `python-debugging.md` `e6774d1ab3190fe96a6b8aa7a3c9184554e60e37` 54–109; `review-findings-analysis.md` `57723ed826479150a6461c012e3402a7421a1f7b` 51–100; `AgenticDevelopment/Workflows/Protocols/Recovery-Protocol.md` `4d1081fe38f8db8da5b9c2634bd4435925b38337` 42–94. | [Capability methods](../Authoritative/Canon/AgenticDevelopment/capability-catalog.md#diagnose-recover-and-rework) translate reproducibility, confidence vs. severity, failure-state preservation, bounded recovery and disposition. No host skill installation or universal hold. |
| H12 review | `CI/CI-Evidence-Model.md` `f4b27e8a2f41c4985d321b72b476d897f6755653` 77–191; `AgenticDevelopment/QA-Evidence-Model.md` `5e5f5e852d11743fc2c19906c0db349b89d27626` 172–221, 276–311, 366–402. | [Worked review record](../../examples/review-and-rework.md) preserves criterion-to-subject evidence, producer/reviewer dispositions, stale-evidence ownership and bounded outcome. No new schema or claim of executed independent review. |
| H13 revision origin | `Architecture/Craig-Architecture-Persistence-And-Migrations.md` `dcef0130e35c745bdc528e6d7ce29ab698c0b401` 25–154. Actual policy: [exact proposal B](https://github.com/craigholland/craig_architecture/issues/2#issuecomment-7392917356), [Craig's approval](https://github.com/craigholland/craig_architecture/issues/2#issuecomment-7393100823). | [Selectable generator-origin policy](../Authoritative/Canon/Supplements/Python/orm-and-migrations.md#selectable-generated-revision-origin-policy) uses the approved wording for explicit selection. Generator creates the revision identity; reviewed custom operations are permitted. No default selection, shared ORM ancestry, packaging mandate or reset authority. |
| H14 Python preferences | `Architecture/Craig-Architecture-Python.md` `906f3a438cd8fc40b71b5f534bdb603bb0268577` 380–462; subject `e5688cd7941134833ac6102fa8d2d4ab15c07ac4` Lighthouse `docs/architecture/standards/Craig-Architecture-Python.md` `c0c743a2ddd4c875549f8c6ea95d50215b40d8e7` 104–118, per source checkpoint. | [Python entry](../Authoritative/Canon/Supplements/Python/README.md) adds a model placement counterexample. Existing optional size/cohesion prompts, configured Ruff/mypy/pytest and packaging guidance stay in place; no changed threshold or tooling default. |

The [Adoption bridge](../Authoritative/Canon/Adoption/README.md) separates practice nature, adoption relationship and technology scope; it retains the ontology-before-binding instruction and formal routes. The Record Identity and transaction rows point to the existing owners (H02–H08) for explicit selection, with separate stack mappings. The native semantic ownership row points to the portable owner without selecting Python's additional conventions. The [local-contract pilot](../Authoritative/Canon/Architecture/LocalContracts/adoption-and-automation.md#start-with-a-useful-governed-area) retains the inherited owner and evidence safeguards. D01–03 are localized in CI, Verification and Python entry points; D04/06/11 in the Planning entry and leaves keep the actual decision, dependent stop condition and only the relevant optionality. No neighboring authority is reassigned. The derived catalog adds only the two new authoritative example records.

## Notes Or Findings

The diagnostic suite runs real read-only CLI subprocesses on disposable trees. It compares bytes/inventory, checks move/delete and scope outcomes, differentiates unchanged/content/stamp-only results, and exercises allowed/outward/zero-file/invalid-source imports without executing fixture code. It is a limited ATX/statically parsed example, not proof of actual scope resolution, Python's dynamic import graph, authority, stale stamps, CI gate sufficiency or production enforcement. Review observations in the worked record and delivery recipe are explicitly fictional. No original evidence, implementation fixture or final-trial input was rewritten; author execution and its exact subject are recorded in the PR. On Windows/KEVEN, Python 3.14.2, all seven disposable diagnostics tests passed. A separate CLI demonstration returned 0 for move/delete candidate reporting, 0 for a stamp-only warning, and 1 for an intentionally outward relative import; the snapshots were byte-unchanged and removed.

## Related Artifacts

- [Source checkpoint](https://github.com/craigholland/craig_architecture/issues/6#issuecomment-7392896252)
- [Accepted semantic-owner analysis](dace-07-consolidation-analysis.md#semantic-overlaps-worth-addressing)
- [Modular practice assignment](https://github.com/craigholland/craig_architecture/issues/13#issuecomment-7393143266)
