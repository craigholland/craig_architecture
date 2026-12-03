---
id: craig-architecture-dace-g1-design-assessment
title: DACE G1 Issue Registration and DACE-02 Design Assessment
summary: Record actual issue delivery, design comparison evidence, preservation and author checks while G2 remains pending.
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
- g1
- design-review
related:
- ../Planning/dace-issue-register.md
- ../Planning/dace-02-information-architecture.md
- ../Planning/dace-02-path-map.json
- dace-assets/g1-design-checks.json
- dace-01-baseline.md
supersedes: []
---

# DACE G1 Issue Registration and DACE-02 Design Assessment

## Context

Craig accepted the baseline and proposed issue structure and explicitly authorized creation of the DACE umbrella/children and beginning DACE-02 on 2026-12-03. This increment implements that limited scope. Substantive restructuring remains behind G2 and later applicable gates. Codex authored/checked this increment; no independent technical review or fresh-agent trial is claimed.

The accepted G0 preparation is preserved as local commit `9a5ea9f68c693e7d2683c8a5ca22b4d3e8098b9d`, based on unchanged main `210a98b3eb50a3675b4005881c3825835dcdc905`. The snapshot retains the exact approved preparation identities and original draft bytes. The current planning master/plan describe G1 authority; G0 reviews/checks retain their original subjects.

## Content

### Actual delivery

The [umbrella #2](https://github.com/craigholland/craig_architecture/issues/2) and all 16 child issues exist. The [register](../Planning/dace-issue-register.md) supplies numbers, URLs, execution states and verified native hierarchy/blockers. DACE-01 #3 is closed as accepted complete; DACE-02 #4 is open for design and G2 review. Other issues are gated backlog and were not dispatched to Dot or trial actors. Issue creation uses self-contained planning briefs and exact preparation identities; it does not expose nonexistent GitHub file links or imply a Git push.

Native hierarchy and dependency mutations were verified by readback, with an acyclic exact blocker graph. The connector was used for issue creation/body/state operations; GitHub CLI supplied the native hierarchy/dependency operations unavailable in the connector. [Official sub-issue API](https://docs.github.com/en/rest/issues/sub-issues) and [dependency API](https://docs.github.com/en/rest/issues/issue-dependencies) identify the operations used; their exact endpoints/readback observations are retained in the native register.

### Design findings

The [DACE-02 proposal](../Planning/dace-02-information-architecture.md) recommends logical views at existing paths. Its complete map covers all 296 baseline files and 187 Markdown documents, retains each proposed target path and names a single coordinating owner per path. Reserved decisions and historical surfaces remain frozen; a coordinator field is not permission to edit or a dispatched engineer.

The supported-reference analysis observed 2,233 occurrences. A Python-only move would move five files, leave 47 literal references requiring repair across 12 source Markdown files and omit all five from the unchanged consumer selector. The concrete numbered-layout scenario would move 211 files (138 Markdown), leave 1,219 references requiring repair across 172 source files and omit 103 previously selected consumer files. The maps were simulated, not executed; native JSON/code/external-pointer work is outside that reference-count boundary. A second analysis run produced byte-identical output with the recorded script identity.

The proposal covers the four logical reader layers, onboarding/task routes, independent practice dimensions, canonical versus navigation ownership, adopter-facing governance accessibility, current ontology/catalog/export/profile/source/evidence bindings, coherent increments and rollback. It expressly leaves concrete changes to blanket reading/applicability instructions for their actual approval owner. No final task savings or trial outcomes are inferred from the design.

### Preservation and verification

All 296 baseline working-file hashes remain unchanged, including five core/policy/profile files, the 395-row source ledger, catalog and all 87 earlier review artifacts. The new G0 reviews/assets are likewise preserved from their accepted local snapshot. Only current planning master/plan scope/status is reconciled; no canonical or implementation correction is applied.

The [command record](dace-assets/g1-design-checks.json) contains exact arguments/cwd/outcomes, issue readback, baseline/accepted-review preservation and final output identities. Normal documentation/source/examples/adoption/tooling checks and catalog freshness are run on this assembled subject. Fixture implementation is unchanged; the accepted G0 22-test/migration observations retain their original subject rather than being relabeled as new executions.

Staging the immutable G0 snapshot exposed preserved CRLF and nine Markdown hard-break whitespace locations in the original input/converted specification. The diagnostic is retained as a formatting observation; those original bytes were not normalized or presented as a strict staged-whitespace pass. The earlier G0 `git diff --check` observed tracked changes only, before adding the new preparation files. The current G1 delta has a separate strict whitespace check. This qualification does not alter earlier command outputs or waive source-preservation requirements.

## Notes Or Findings

This completes the authorized backlog registration and supplies the DACE-02 design proposal for G2 review. The DACE-02 issue remains open while the organization/compatibility decision is pending. No substantive restructuring, source correction, new standard/profile/ontology axis, live trial, agent dispatch, merge, remote Git push, version assignment or collection publication is claimed or authorized by this assessment. The requested GitHub issue publication occurred within the explicit user scope.

Native `dace-g1-design-checks-v1`, governed here, records base/accepted preparation subjects, actual commands, preservation comparisons, issue/graph readback, analysis repeat hashes, the G0-formatting diagnostic qualification, author review observations and output hashes excluding itself. It is author evidence, not an approval token, conformance profile or new ontology class.

## Related Artifacts

- [Umbrella #2](https://github.com/craigholland/craig_architecture/issues/2)
- [DACE-02 #4](https://github.com/craigholland/craig_architecture/issues/4)
- [G2 proposal](../Planning/dace-02-information-architecture.md)
- [Native path/owner map](../Planning/dace-02-path-map.json)
- [Actual checks and preservation](dace-assets/g1-design-checks.json)
