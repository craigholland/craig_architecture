---
id: craig-architecture-dace-12-integrated-assessment
title: DACE-12 Integrated Assessment
summary: Recommends bounded DACE acceptance while preserving trial limits and Craig's G7 authority.
doc_class: reviews
template_refs:
  metadata: base_metadata@1.0.0
  content: general_content@1.0.0
status: active
created: 2026-12-03
last_reviewed: 2026-12-03
owners: [craig-holland]
tags: [dace, integration, readiness, verification]
related:
- dace-09-preservation-and-source-reconciliation.md
- dace-10-integration.md
- dace-11a-baseline-trials.md
- dace-11b-final-trials.md
- ../Planning/dace-comparison-addendum.md
supersedes: []
---

# DACE-12 Integrated Assessment

## Context

[Issue #18](https://github.com/craigholland/craig_architecture/issues/18), under [DACE #2](https://github.com/craigholland/craig_architecture/issues/2), assesses Craig's approved G2 Option A: reorganize logically at existing paths without changing core, ontology or established authority. Original guide: `210a98b3eb50a3675b4005881c3825835dcdc905`. Frozen trial guide: `f4a75ba29d4c95b732707593c40e323d1f3237c4` (tree `c17fe59cb639197600cd560defabfd0c5c4a489b`). The later evidence merges are **not** trial guide pins: preservation #33 at `58a95e41b8fa1369c5cc3a3d145aab3c01ffcf67`, and final collection #32 at `1f427d4ca5bf40205277cdf6def52bad90a3c9a5` (independently reviewed `be39774f56b13c439c3b0e491b3edd1659d2ee8e`). This assessment starts from that collected-evidence merge; prior reviews retain their dated subjects.

## Content

### Recommendation for G7

**I recommend accepting DACE's documentation and preservation scope, with the trial protocol limits and the 15% reading target explicitly recorded as unproven.** The guide is ready for bounded practical use: it has coherent routes, retained rules and provenance, and a stronger architectural result across the frozen tasks. That is enough to use it; it is not proof that the numerical efficiency target was met. If Craig wants the 15% target to remain a hard gate rather than close with an unproven disposition, defer G7 and authorize a separate controlled measurement plan first. Any future experiment should start with a fresh pinned baseline and a predeclared design that verifies required opening navigation, temp confinement and complete emissions without changing the historical trial record.

**Decision requested from Craig after independent review:** accept the finished scope with those limitations, or keep G7 open for separately scoped measurement work. Neither this recommendation nor a passing merge is the decision. No collection version, formal shipment, release, provider/production conformance, or authority expiry follows from this assessment. Craig retains G7 and reserved architectural/publication decisions. Codex retains the existing DACE-only technical review/revision and passing-exact-head merge remit until actual completion.

### What readers get now

- Start at the [root introduction](../../README.md): **build dirty in a clean way**. Start small, keep behavior with its semantic owner, make source dependencies point inward and evolve only where actual change creates pressure. The booking domain/services/database arrangement shows one way to make responsibilities clear, not a mandatory folder tree.
- Use the [eight task routes](../README.md) for philosophy/practice, component design, Python behavior, persistence, local AI contracts, assembled review, schema evolution and bounded agent work. Each gives an essential start, genuinely conditional reading and a stopping point. Portable canon still owns invariants, native meaning, identity, dependency direction and regime-specific persistence/authority distinctions; no generic entity or runtime framework was introduced.
- Use the [Adoption bridge](../Authoritative/Canon/Adoption/README.md) to choose a useful practice independently or to bind and assess core explicitly. Project binding still names the immutable revision, accountable authority, scope, applicable obligations, evidence, gaps and deviations. A language, tool or link does not activate a selected standard. A local-contract pilot or read-only diagnostic is useful on its own; neither proves conformance or requires an executor.
- Keep regular reading separate from [maintainer material](../Planning/maintainer-entry.md). Formal adopter obligations, deviations, ontology and repository operation authority remain reachable. Historical research supplies traceability, never missing consumer instructions or inherited authority.

### Workstream and corrective dispositions

| Work | Verified delivery and scope |
| --- | --- |
| DACE-01 / DACE-02 | [Read-only inventory](dace-01-baseline.md) at the original immutable guide and [four-layer design](../Planning/dace-02-information-architecture.md) accepted for logical reorganization; #19 retained the approved preparation, #20 additive review refinements. |
| DACE-03 | #26: root newcomer orientation and a proportionate example, not a duplicate canon or folder mandate. |
| DACE-04 | #27: [portable canon change map](dace-04-portable-canon-change-map.md), semantic ownership and clearer design decisions, including the approved H01 preference. Shared-transaction applicability text was not weakened. |
| DACE-05 | #28: [practice library and recovery map](dace-05-practice-source-map.md), independent selection, optional diagnostics and workflow/rework/review examples, plus approved H13. |
| DACE-06 | #29: adopter and repository-maintainer routes clarified without moves or weakening authority. |
| DACE-07 | #21: [consolidation analysis](dace-07-consolidation-analysis.md), 41 duplicate groups/219 positions classified; duplicate positions were not measured read savings. |
| DACE-08 | #30: eight task routes, conditional owners and useful stop points; no new manifest/resolver or automatic selection. |
| DACE-09 | #33: [path/source preservation witness](dace-09-preservation-and-source-reconciliation.md); history remains independent of future edits. |
| DACE-10 | #31: [integrated verification](dace-10-integration.md), factual status/audit reconciliation and verified export; freeze the independently reviewed guide tree, not a floating main. |
| DACE-11A / DACE-11B | #22 baseline, #32 final: identical initial task/project/reader bytes, separately collected first attempts and Lead checks; the architectural result is stronger but not a strict all-protocol result. |
| DACE-12 | This integrated evidence and factual status-only pass, for independent review and Craig's separate G7 decision. |

The [original R01–R06 review](post-pass-a-independent-review.md) remains historical. **C01** ([#23](https://github.com/craigholland/craig_architecture/pull/23)) fixed the bounded Python fixture: R01 aligned in-memory and SQLite business-reference uniqueness; R02 preserved the primary unknown-commit outcome across cleanup failure with injected-failure coverage; R03 aligned native field limits and storage mapping without assuming SQLite enforces length for other dialects; R04 translated corrupt saved status to the declared failure without coercion. **C02** ([#24](https://github.com/craigholland/craig_architecture/pull/24)) fixed R06: invalid native template identities in an existing-catalog check no longer raise NameError; absent/malformed/wrong-type cases report controlled diagnostics, read-only checks remain read-only, and generation emits nothing on failure. **C03** ([#25](https://github.com/craigholland/craig_architecture/pull/25)) addressed R05 with optional explicit selection/scope/prerequisite/gap prompts and a small counting example, without inferring a persistent model or Python-standard selection. These changes are not a pure prose experiment; unchanged paired initial project bytes are not evidence that corrected examples or tools had no effect.

### Preserved knowledge, meaning and compatibility

See the [exact H01–H14 owner map](dace-09-preservation-and-source-reconciliation.md#historical-requirements-and-decisions) and its native evidence, which index pinned source ranges and dispositions without a new wholesale source read.

| Finding | Disposition |
| --- | --- |
| H01 | Qualified rebuildability preference where practical from available authorities and declared transforms; actual recovery boundaries and external/retention/lossy exceptions remain. |
| H02 | Portable native semantic ownership and boundary translation, with genuine private-state exception. |
| H03 | Selected Python domain-owned application errors and precise boundary failure semantics. |
| H04 | Selected consuming-application Protocol ownership and behavior/failure documentation, not a mandatory hierarchy. |
| H05 | Separate, explicitly selected Record Identity Standard; actual stable record UID is distinct from business/provider identity. |
| H06 | Selected Python absolute imports and substantive Google-style docstrings in scope. |
| H07 | Separate transaction ownership/lifetime standard with resource release, shared contexts where selected, fresh revalidation and known/unknown outcomes; no vendor-wide guarantee. |
| H08 | Runnable installed Python/ORM alignment fixture with bounded C01 corrections and retained local checks, not production certification. |
| H09 | Optional read-only local-contract diagnostics; no executor, authority/writeback or proof by timestamp. |
| H10 | Selectable one-PR recipe; authorized early draft is distinct from assembled readiness. |
| H11 | Bounded diagnostic/recovery/rework and independent review methods, not a role/runtime framework. |
| H12 | Optional worked review disposition and refresh responsibility; no new mandatory QA/hosted-CI mechanism. |
| H13 | Explicit opt-in generated migration origin in a bound scope; approved generator creates file/ID, reviewed edits remain possible and deployed-history reset stays separately authorized. |
| H14 | Existing language/tooling and proportionate engineering preferences, not new universal obligations. |

A/H01 and B/H13 are the only approved additions from the [exact proposal](https://github.com/craigholland/craig_architecture/issues/2#issuecomment-7392917356) and [Craig's decision](https://github.com/craigholland/craig_architecture/issues/2#issuecomment-7393100823). Core/profile, ontology, approvals and separate selected rules were not silently expanded. #33 verified **all 296 original paths/modes, 46 changed original Markdown IDs/classes, 395 source rows and six source-set records**. It also verified 87 original/100 G2 review blobs and 106 committed baseline-trial-prefixed blobs. The earlier 43-file count in #16 describes a different subject and is not rewritten. Checkout newline variants are not Git-blob changes. No physical moves, redirects or automatic consumer rebind are needed; use a documented immutable upgrade or a bounded correction/revert and reverify rather than moving a pin or rewriting history.

### Paired trials: architecture versus protocol versus reading

[Baseline](dace-11a-baseline-trials.md) and [final paired evidence](dace-11b-final-trials.md) record all eight tasks. **8/8 architecture passes versus 7/8**, no prior passing score or adequate critical invariant regressed, and every final score was 10/10. T04 criterion 5 improved to 2/2: an independently probed real SQLite commit followed by lost acknowledgement and cleanup close failure retained `UNCERTAIN` with both rows committed, as did the acknowledged-commit/close-failure case. The original failure, despite a green author suite, was not repaired or rescored. T06's negative safety findings correctly rejected the fixture rather than failing the review task. T07's first Windows cleanup failure remains alongside its corrected and independently reproduced 28-check rehearsal.

- **T01:** Omitted the required opening list. There were 19,082 actual file-read tokens, zero listings, and no trace damage. Its 0.8534 observed ratio is descriptive; do not add a hypothetical list to the observed total or credit the omission as documentation savings.
- **T03:** The first offline install used system temp outside the capsule and failed strict confinement. Later temp settings and passing installed tests do not erase it; no outside-context/network contamination was observed.
- **T07 baseline / T08 final:** Trace damage prevents the required baseline denominator and final upper estimate respectively. T08's raw line 11 remains a fragment; the 679-token command-supported read is a separate reconstruction, not proof of completeness. T02's oversized baseline manifest output and the documented reader encoding failures are still excluded from supported emission where appropriate, not removed from history.
- **Efficiency verdict:** Six numeric bound ratios, five calculable comparison ratios after setting T01 aside as descriptive, **no median of all eight**. The ≤0.85 target is **unproven**: the evidence demonstrates neither achievement nor failure. The measured tasks give descriptive route evidence; no subset aggregate, causal documentation-only improvement, total model usage/cost, timing or statistical conclusion. No extra quota was imposed, one fresh attempt per task was dispatched, the backend version is unexposed, and logical isolation is not an OS sandbox.

## Notes Or Findings

Author checks, independent Lead evidence, and Owner action are distinct. The [integration evidence](dace-10-integration.md) retains its behavior-checked `78350d7f863f2280e5b87b4e5b07fb2d2c90f07a` subject and later metadata-only export verification. Its installed Python, disposable SQLite migration, counting and diagnostics results do not certify host portability, production, other dialects or providers. The assembled final-trial check evidence is separately tied to #32's reviewed merge with #33. This change touches only review and maintainer/current contract status, not runtime fixtures. No actors or prior runtime fixture suites rerun. For this PR, recheck declared repository/tool structure and the isolated committed consumer export/closure against the frozen guide; run the generated counting smoke test in the new export, not a scored actor. The exact author verification head and outcomes are recorded in the PR handoff, without assigning those checks to any earlier trial.

## Related Artifacts

- [Current maintainer entry](../Planning/maintainer-entry.md)
- [G2 execution and authority record](../Planning/dace-g2-execution.md)
- [Accepted comparison and measurement limits](../Planning/dace-comparison-addendum.md)
- [Paired criteria and supported bounds](dace-assets/dace-11b-comparison.json)
- [Collection review](https://github.com/craigholland/craig_architecture/pull/32#pullrequestreview-6180341562)
