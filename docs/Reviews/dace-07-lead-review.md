---
id: craig-architecture-dace-07-lead-review
title: DACE-07 Lead Review of PR 21
summary: Verify Dot's bounded analysis and static arithmetic while requesting an explicit canonical-versus-checkout baseline hash.
doc_class: reviews
template_refs:
  metadata: base_metadata@1.0.0
  content: general_content@1.0.0
status: active
created: '2026-12-03'
last_reviewed: '2026-12-03'
owners:
- craig-holland
tags:
- dace
- independent-review
- provenance
related:
- ../Planning/dace-g2-execution.md
- dace-assets/dace-07-lead-review.json
- dace-assets/review_dace07.py
- dace-11a-baseline-trials.md
supersedes: []
---

# DACE-07 Lead Review of PR 21

## Context

Craig reported Dot's submitted PR #21 and requested review during the G2 execution pass. Codex reviewed exact head `058041ed2c307c960e6f69c6ae4bedb99861073e` against base `588d7c60d70429e3d11e403100da1e221c585b18`. Main includes Craig's merged PR #20, which adds issue-register annotations only. Dot's analysis subject remains original guide `210a98b3eb50a3675b4005881c3825835dcdc905`.

This is independent of Dot's authorship, on the same host, without organizational/OS isolation or production certification. A submitted PR establishes bounded-work delivery, not an installed receiver or general multi-project runtime isolation.

## Content

Only the two assigned new review/evidence paths change. All 41 normalized duplicate groups and 219 path/body/Git-line occurrences reproduce against pinned source blobs. All eight static-route calculations reproduce: T03 has a 180-token repetition upper bound, T06 195, others zero. Recommendations distinguish useful local guards, avoidable generic boilerplate and preserved historical observations; no measured usability savings or canonical edits are claimed.

The [one-off review script](dace-assets/review_dace07.py) verifies this arithmetic and extracts a new read-only Git archive of the exact PR subject. The [native results](dace-assets/dace-07-lead-review.json) record successful document/source/example/adoption checks, all 71 tooling tests and Git whitespace. No fixture behavior changed or needed execution for this analysis-only PR.

### P2 — Baseline hash representation is ambiguous

At native companion line 6, `source_baseline_sha256` is `dcb1f0576ac65f453ef27a7642784a570b6c1a19db63da14482c10826cd09917`. This matches converting the committed baseline JSON to CRLF. The committed blob `807f0358c9f7d0ead1402758cd2b72ba53bd388b` has raw SHA-256 `56e8817df9d877496c7cd648ca4d2afa07bde27f4f07bbf493222f1ae990e845`. A clean Git archive cannot reproduce the unqualified reported hash.

Requested correction: record revision/path and canonical raw Git-blob hash; separately label any retained checkout hash and its CRLF representation. Do not normalize or modify the historical baseline. The group/coordinate/arithmetic checks otherwise pass. The initial strict raw-hash assertion exposed the mismatch; the diagnostic rerun records both representations explicitly instead of silently treating them as identical.

### Ownership and readiness

The analysis table names coordinating workstreams, not editing rights. Adoption/README remains DACE-05-owned under the approved design; DACE-06 supplies governance review. Its future bridge/practice edits wait for the actual DACE-07/C03 dependencies and one named implementer. Analysis acceptance would not approve new applicability, content implementation, merge or release.

## Notes Or Findings

Codex submitted a commit-anchored **REQUEST_CHANGES** review, ID `6177452956`, with the bounded provenance correction and direct instructions for Dot to reply with its corrected head and verification. No further owner decision is needed for that routine evidence correction. DACE-07 remains open pending the response/recheck and actual completion boundary. This record retains its exact reviewed subject; a later revision receives an additive recheck disposition.

Fresh baseline results are separate: seven of eight tasks adequate and one critical persistence failure. Those real outcomes do not replace or invalidate the explicitly static DACE-07 calculations. No new trial result is attributed to Dot's analysis.

## Related Artifacts

- [PR #21 and direct review](https://github.com/craigholland/craig_architecture/pull/21#pullrequestreview-6177452956)
- [Assignment #5](https://github.com/craigholland/craig_architecture/issues/5)
- [G3 proposal](../Planning/dace-g3-decision-proposal.md)
