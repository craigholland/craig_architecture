---
id: craig-architecture-dace-09-final-preservation
title: DACE-09 Final Preservation and Source Reconciliation
summary: Maps the frozen guide to its original paths, decisions, and retained source evidence.
doc_class: reviews
template_refs:
  metadata: base_metadata@1.0.0
  content: general_content@1.0.0
status: active
created: 2026-12-03
last_reviewed: 2026-12-03
owners: [craig-holland]
tags: [dace, preservation, traceability]
related:
- dace-g2-preservation.md
- lighthouse-source-reconciliation.md
- dace-05-practice-source-map.md
- dace-assets/dace-09-final-preservation.json
supersedes: []
---

# DACE-09 Final Preservation and Source Reconciliation

## Context

Additive author evidence for [Issue #6](https://github.com/craigholland/craig_architecture/issues/6#issuecomment-7394466920). The guide subject stays at frozen `f4a75ba29d4c95b732707593c40e323d1f3237c4`, tree `c17fe59cb639197600cd560defabfd0c5c4a489b`; this report does not elect a later guide. Distinct comparators are original `210a98b3eb50a3675b4005881c3825835dcdc905`, G2 checkpoint `d3b35c5ae08ba291e064c56b957e67be12c685df`, and merged baseline-trial evidence `504c5a799099bd6ff293ee232a60400f8faa47cd`. No live actor inputs, outputs or logs were inspected or modified; no files from draft PR #32 were imported.

## Content

### Path, identity and evidence preservation

| Boundary | Verified result |
| --- | --- |
| Original paths | All **296** identity mappings: 241 retained with the same raw blob/mode, 55 changed at their original path, no removal, move or mode change. The final guide has 155 additions and 451 paths in total. |
| Original metadata | All **46** changed original Markdown files retain their declared IDs/classes. Relative to the integration base used for #16's 43-file check, the final changed set additionally includes `docs/Planning/buildout-status.md`, `docs/__ai__.md` and `tools/__ai__.md`. The earlier count and evidence remain intact. |
| Historical evidence | The original 87 and G2 100 review blobs retain their own subjects, and 106 committed baseline-trial-prefixed paths retain their raw blobs. The T04 baseline failure and T07 damaged trace were not rewritten. |
| Source ledger and rules | All 395 rows and all six source-set records are preserved in the exact same ledger blob (379 revised, 11 excluded, 5 split). Core/profile, ontology, owner approval/version policy and the distinct Python, Record Identity and transaction standards are raw-blob identical. |

The [native witness](dace-assets/dace-09-final-preservation.json) enumerates original/current paths and blob IDs, modes, declared document IDs/classes (blank where not declared), dispositions, and the actual first-parent integrating PRs per path. A PR association describes a recorded path transition, not requirement authority or pre-DACE authorship. The versioned guide remains at existing paths; any rollback is a reviewed correction/revert of a bounded change, not rewriting recorded history.

Raw Git identity is the preservation evidence. Checkout SHA-256 can differ by newline conversion. This fresh Windows checkout showed 99 of 100 G2 review files as newline-only variants and no substantive byte differences after CRLF-to-LF normalization. Codex's [separate checkout observation](https://github.com/craigholland/craig_architecture/issues/6#issuecomment-7394396889) counted five newline-only variants on its particular checkout. Those configuration-dependent counts are not competing Git-blob counts.

### Historical requirements and decisions

The native map records exact ledger source IDs, pinned blobs and ranges for targeted recovery. H02–H08 carry the exact source locators from the [bounded Pass A matrix](lighthouse-source-reconciliation.md#requirement-level-reconciliation-matrix). H01/H09–H14 use the [verified source checkpoint](https://github.com/craigholland/craig_architecture/issues/6#issuecomment-7392896252) plus the [practice source map](dace-05-practice-source-map.md). Codex's 339 path/blob checks are historical evidence, not a full semantic reread or a runtime proof in this audit. [Exact proposal A/B](https://github.com/craigholland/craig_architecture/issues/2#issuecomment-7392917356) and [Craig's approval](https://github.com/craigholland/craig_architecture/issues/2#issuecomment-7393100823) apply only to those scoped additions.

| Finding | Current entry or owner | Disposition and limit |
| --- | --- | --- |
| H01 | [Projection recovery limits](../Authoritative/Canon/Persistence/state-ownership-and-projections.md#state-recovery-limits-honestly) | Approved qualified preference, not full-history or universal recovery. Preserve practical recovery constraints and external, retention and lossy exceptions. |
| H02 | [Semantic types](../Authoritative/Canon/DomainModeling/semantic-type-ownership.md#choose-the-owner-by-meaning-and-consumers) | Preserved portable semantic type ownership, boundary translation and genuine private-state exception. No mandatory hierarchy. |
| H03 | [Domain errors](../Authoritative/Canon/Supplements/Python/implementation-standard.md#central-domain-owned-application-errors) | Preserved selected Python rule: centralized application errors with precise failure semantics and boundary translation; no generic hierarchy. |
| H04 | [Consuming Protocols](../Authoritative/Canon/Supplements/Python/implementation-standard.md#consolidated-consuming-application-contracts) | Preserved selected Python rule: consuming-application ownership, cohesive narrow Protocols and explicit behavior/failure documentation. |
| H05 | [Record identity requirements](../Authoritative/Canon/Persistence/record-identity-standard.md#technical-requirements-in-the-selected-scope) | Preserved the strictly selected record identity rules, separate relationships/business/provider identity and actual UID retention; no automatic UUID selection. |
| H06 | [Absolute imports](../Authoritative/Canon/Supplements/Python/implementation-standard.md#absolute-imports-in-production-and-tests) | Preserved selected absolute imports, meaningful Google-style documentation and its production/test applicability without making Python mandatory. |
| H07 | [Transaction ownership/lifetime](../Authoritative/Canon/Persistence/transactions-and-concurrency.md#transaction-ownership-and-resource-lifetime-standard) | Preserved selected logical ownership and resource lifetime, shared context, read release before external I/O, fresh revalidation, cleanup and unknown commits; separate SQLite/SQLAlchemy mapping, no provider atomicity. |
| H08 | [Installed fixture scope](../../examples/python/README.md#owned-surfaces-and-claims) | Preserved bounded executable alignment fixture. C01 fixes fixture behavior, not normative meaning; #16 checked the local installed fixture/migration, not another dialect, runtime or production. |
| H09 | [Diagnostic example](../../examples/local-contract-diagnostics/README.md#try-it-on-disposable-fixtures) | Optional read-only candidate/stamp/import diagnostics; deliberately no executor, writeback, automatic authority, mandatory gate or proof from stamps. |
| H10 | [Feature PR recipe](../../examples/single-contributor-workflow.md#optional-feature-pr-delivery) | Optional one-PR recipe, includes authorized early draft after coherent slice and assembled verification before readiness; no compulsory ladder, provider or universal pause. |
| H11 | [Recovery and rework](../Authoritative/Canon/AgenticDevelopment/capability-catalog.md#diagnose-recover-and-rework) | Optional diagnosis/recovery/review methods; preserve failure, reproduce before attribution, and separate confidence from severity. No host skill or role framework. |
| H12 | [Worked review record](../../examples/review-and-rework.md#subject-criteria-and-evidence) | Optional fictional disposition with subject-bound evidence and stale-evidence refresh ownership; no new QA schema, hosted provider or independent trial claim. |
| H13 | [Generator-origin policy](../Authoritative/Canon/Supplements/Python/orm-and-migrations.md#selectable-generated-revision-origin-policy) | Approved opt-in origin policy for explicitly covered migrations. Generator creates revision file/ID; reviewed edits allowed; reset remains separately authorized. No implied selection by tool or stack. |
| H14 | [Python conventions](../Authoritative/Canon/Supplements/Python/README.md#binding-decisions) | Already-present proportionate size/cohesion and configured tools/packaging conventions surfaced; no exact size gate, mandatory stack or new meaning. |

Source frameworks and shared ORMs, hosted providers, runtime execution/infrastructure, task executors, bot rosters, and automatic verification/writeback remain unselected. The source links are maintainer provenance, not prerequisites or inherited authority. The portable reader guidance remains local. Unproved runtime behavior, measured adoption benefit and final acceptance remain gaps, not findings erased by a preserved blob or a new route.

## Notes Or Findings

Verification on Windows/KEVEN (Python 3.14.2, Git 2.52.0.windows.1, PyYAML 6.0.4): run the [read-only helper](dace-assets/audit_final_preservation.py) with `--check` to reproduce the native witness. It uses pinned Git trees and raw blobs; `--checkout-eol` reports separate checkout observations to stderr. During authoring, two non-Git ledger fields exposed an overly narrow lookup in the new helper; those were corrected before generating the final witness, without changing the ledger. The [declared repository checks](../../tools/README.md) and 75 tool regressions passed, including docs/catalog/source/examples/adoption and whitespace. No source checkout, old fixture/collector, final actor or provider command was run.

This is scoped preservation and reconciliation, not a new standard, conformance decision, final trial assessment, G7 acceptance or release. Trial evidence and final readiness remain separately owned.

## Related Artifacts

- [Additive source checkpoint](https://github.com/craigholland/craig_architecture/issues/6#issuecomment-7392896252)
- [Increment audit](https://github.com/craigholland/craig_architecture/issues/6#issuecomment-7393284803)
- [Frozen baseline assessment](dace-11a-baseline-trials.md)
- [Integration evidence](dace-10-integration.md)
