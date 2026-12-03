---
id: craig-architecture-dace-10-integration
title: DACE-10 Integration and Consumer Verification
summary: Records the checked integrated guide, compatibility, and remaining trial gates.
doc_class: reviews
template_refs:
  metadata: base_metadata@1.0.0
  content: general_content@1.0.0
status: active
created: 2026-12-03
last_reviewed: 2026-12-03
owners: [craig-holland]
tags: [dace, integration, verification]
related:
- ../Planning/dace-g2-execution.md
- dace-g2-preservation.md
- dace-assets/dace-10-integration-checks.json
supersedes: []
---

# DACE-10 Integration and Consumer Verification

## Context

[Issue #16](https://github.com/craigholland/craig_architecture/issues/16) integrates existing-path G2 changes on main `3da0f7bfef58995f17ce3502d154a1491f976e05`. The behavioral subject is `78350d7f863f2280e5b87b4e5b07fb2d2c90f07a`: reconciled root/docs/tools contracts, five current planning records and accurate review dates. The first follow-up `369b12a67005230fb1895bf97a8a8d9b64cbd193` added only the review records. The subsequent C03 review-date correction changes only two consumer metadata fields and the review records. The behavior tests remain tied to the original checked subject; no implementation, fixture or rule changed.

## Content

- **Integrated scope.** PRs #26–30 deliver the root introduction, portable canon, independent practices, governance/access and eight task routes at existing paths. The [independent audit](https://github.com/craigholland/craig_architecture/issues/16#issuecomment-7393658576) remains tied to `e7499b3f5af3d33b05888c67aff783cf6e2c6935`. Its P3 stale status is corrected in the [current execution record](../Planning/dace-g2-execution.md) and scoped proposal without changing the earlier subject. A/H01 and B/H13 are the [two approved additions](https://github.com/craigholland/craig_architecture/issues/2#issuecomment-7393100823), implemented by #27 and #28: a qualified rebuildability preference and an explicitly selected generator-origin policy, neither automatic nor universal.
- **Preservation.** Git object comparisons retained all 296 paths from `210a98b3eb50a3675b4005881c3825835dcdc905`, stable IDs/classes in changed original Markdown, all 87 original and 100 G2 checkpoint review artifacts, and 106 frozen-trial-prefixed artifacts from the baseline merge. The 395-row ledger, exact core/profile mapping, ontology, approval/version decisions and selected Python, record identity and transaction standards remain byte-unchanged. No original-path redirect or repo migration is needed. The [additive #6 source checkpoint](https://github.com/craigholland/craig_architecture/issues/6#issuecomment-7392896252) retains its source identities and subject; this report adds no revision of their dispositions.
- **Metadata and navigation.** Inspected the 38 actual consumer Markdown paths added or changed by PRs #26–30. Only the 29 stale review dates needed correction; the other dates were already current. Separately, the [C03 follow-up](https://github.com/craigholland/craig_architecture/issues/16#issuecomment-7394017030) corrects two dates for PR #25: [project binding aid](../../templates/project-binding.md) and [compact adoption record](../../examples/compact-adoption-record.md). These are outside the 29-of-38 inventory. Consumer prose, headings, IDs and indexed metadata were not changed by this increment. Deterministic catalog regeneration matched the original canonical bytes. The exported guide retains practice, formal adoption and ontology routes without requiring maintainer research. The selector already includes the diagnostic README, code and tests; no selector change.
- **Compatibility and rollback.** Existing pins keep their old meanings. Do not silently repoint an adopter or rollback by deleting history. If a route or integration record regresses, use a reviewed forward correction or revert the bounded affected commit(s), then rerun local closure/catalog/source checks, the committed export, and behavior checks affected by that change. An adoption upgrade remains an explicit comparison and decision at immutable revisions; any release assignment or broader normative change still has its separate owner.

## Notes Or Findings

Windows/KEVEN, Python 3.14.2: **75** tool tests, **7** repository diagnostics tests, **30** installed-fixture tests, **3** generated counting tests, and **7** exported diagnostics tests passed, with no failures or skips. The fresh editable install used only the committed fixture copy and local cached wheels. The disposable SQLite migration generated a reviewed-shape schema and passed UUID/FK retention through a rename, drift and reset checks. Export/verify used the committed subject and the exported `spec/` directory: 187 manifest entries, original diagnostic bytes, no maintainer plans/reviews, and re-verification after running the supplied tests. Temporary experiment outputs were removed. The revised-head structural/export recheck compares 187 manifest entries against the behavior-checked subject: exactly the two C03 SHA-256 digests differ, with file lengths, paths, origins and all other digests unchanged. Behavioral checks were not rerun for date-only changes. The [check record](dace-assets/dace-10-integration-checks.json) lists exact command forms, versions and limits.

These are author structural and bounded runtime observations, not hosted assurance, another dialect's migration proof, provider enforcement, conformance, or a comparative trial. Fixture/tool correction effects remain separate from reading effects. Preserve the frozen baseline and T04 failure, retain missing-bound caveats including T07, and apply the [accepted comparison](../Planning/dace-comparison-addendum.md) only after the authorized freeze and matched runs. Codex independently reviews and merges a passing integration head before freezing the guide. G6/G7, final actors, Craig's acceptance, version and release remain pending.

## Related Artifacts

- [Current execution record](../Planning/dace-g2-execution.md)
- [Preservation checkpoint](dace-g2-preservation.md)
- [Native check evidence](dace-assets/dace-10-integration-checks.json)
