---
id: craig-architecture-dace-g3-decision-proposal
title: DACE G3 Scoped Decision Proposal
summary: Propose concrete consumer-entry and adoption wording, bounded corrective release and deferred source-derived decisions without implementing them.
doc_class: planning
template_refs:
  metadata: base_metadata@1.0.0
  content: planning_content@1.0.0
status: draft
created: '2026-12-03'
last_reviewed: '2026-12-03'
owners:
- craig-holland
tags:
- dace
- g3-proposal
- adoption
related:
- dace-g2-execution.md
- dace-02-information-architecture.md
- dace-execution-plan.md
- ../Reviews/dace-g2-preservation.md
- ../Reviews/post-pass-a-independent-review.md
- dace-comparison-addendum.md
- ../Reviews/dace-11a-baseline-trials.md
- ../Authoritative/Identity/core-profile-obligations.md
- ../Authoritative/Canon/Adoption/README.md
supersedes: []
---

# DACE G3 Scoped Decision Proposal

## Objective

Make material G3 decisions concrete. The proposals below do not themselves change requirements or release work. Under the approved G2 direction, bounded explanatory implementation can proceed on assignment; use G3 for changes in normative meaning, applicability or obligation, not as a blanket approval gate for prose.

## Inputs

- [G2 execution authority](dace-g2-execution.md), approved existing-path design and exclusive workstream owners.
- At the reviewed pre-intervention subject `504c5a799099bd6ff293ee232a60400f8faa47cd`, root README Scope said “Adoption starts with the active core profile.” The Adoption bridge said to read the ontology before interpreting a document as binding; the local-contract adoption guide framed its choices under the approved core and adopted conventions.
- Existing [core obligations](../Authoritative/Identity/core-profile-obligations.md), selected-standard owners, ontology and approval policy remain unchanged.
- [Preserved R01–R06](../Reviews/post-pass-a-independent-review.md) and [H01–H14 continuity](../Reviews/dace-g2-preservation.md). Discovery is not activation of a recovered rule.
- [Fresh DACE-11A assessment](../Reviews/dace-11a-baseline-trials.md): eight attempts, seven adequate outcomes and a critical T04 failure. See the [verified delivery and authority checkpoint](dace-g2-execution.md#verified-delivery-and-authority-checkpoint--2026-12-03) for merged subjects, temporary DACE delegation, and Craig's acceptance of the frozen-baseline [comparison targets](dace-comparison-addendum.md). This does not establish final trial results.

## Proposed Work

### G3-A — Consumer entry and formal-adoption boundary

DACE-03 (#11) releases this direction for the **root entry only** as explanatory implementation of G2. Preserve the actual core, ontology and policy owners. DACE-06 coordinates review; DACE-05 retains ownership of Adoption/README and the practice work under its own assignment and dependencies.

Proposed root introduction:

> Craig Architecture helps teams make important rules, responsibilities and boundaries clear while keeping software practical to build and easy to change. Build dirty in a clean way: use enough structure to preserve meaning and safe change, and strengthen it as understanding grows.
>
> Start with the architectural principles for the overall approach, or choose a practice that solves your current problem. Practices and technology conventions state their own scope and prerequisites. Using one practice does not by itself claim formal Craig Architecture conformance.
>
> For formal adoption, start with the active core profile and approved selection/version policy. Record the immutable guide revision, scope, accountable owner, applicability and honest gaps. The collection has no assigned release version. Broader practices apply when their stated scope and project selection make them applicable.

The final implementation uses direct existing local links. A short entry cannot replace the actual requirement owners or claim whole-system guarantees. The root remains at its current path and retains ontology metadata/body structure.

Deferred Adoption/README routing clarification for **DACE-05**, not part of an independent root-only G3-A release:

> To use an individual practice, read its owning explanation, genuine prerequisites and your project's applicable local contracts. Related links do not select other practices or expand scope. Read the linked ontology before interpreting a document as binding. For formal core adoption, apply the existing core obligations, including the adopted documentation ontology, and record the exact revision, scope and gaps.

This candidate preserves the ontology-before-binding instruction rather than silently waiving it. The proposed change separates using an idea from interpreting a prescription as an adopted binding rule. A project already bound to an applicable rule cannot shed that obligation by renaming its work “selective adoption.” Independent consumers do not gain permission to claim a selected standard while ignoring its prerequisites or constraints. DACE-05 owns all G3-B/G3-C and this candidate's edits to the bridge in one coordinated PR after its dependencies; no narrow governance edit bypasses them.

### G3-B — Proportionate independent local-contract route

Recommend adding the following clarification to the existing LocalContracts adoption explanation under DACE-05 ownership, after C03 and its applicable design review:

> A project can use local AI contracts as an independently useful practice. Inspect a coherent source area, name its actual owner, rules, dependencies, public surfaces, gaps and runnable checks, and maintain those facts as code changes. Use the project's adopted documentation conventions. Formal Craig Architecture core adoption additionally carries the existing core ontology and binding obligations; a local-contract pilot alone makes no core-conformance claim. A selected practice still retains its own stated meaning and prerequisites.

Keep existing contract-discovery, reconciliation, trust and verification details. Do not require a contract per folder, an executable Markdown runner, a universal contract schema, an entire application architecture or a new binding format. This proposed clarification must be checked against all linked owner pages; it does not authorize deleting scoped safeguards. Content editing waits for #13's actual dependencies, including DACE-07 analysis and C03.

### G3-C — Layer/practice descriptions and route implementation boundary

Recommend using the approved G2 table in the existing Adoption/README: name/problem, owner, nature, adoption relationship, technology scope and genuine prerequisites. Keep those three descriptions independent. Do not add metadata fields, classes, per-practice profiles, a resolver or a mandatory downstream table. Formal conformance and deviation routes remain visible alongside ordinary practice discovery.

DACE-08 may propose essential/conditional/deeper routes for the frozen eight tasks after baseline, using actual owners and examples. Do not make every metadata-related link a reading dependency. A route cannot waive an applicable standard, contract or authorization. Concrete detailed practice additions and consolidations still wait for their source/review and correction dependencies; G3-C does not approve them wholesale.

### G3-D — Bounded corrective implementation release

The three bounded corrective assignments were released after baseline capture and merged through PRs #23–25. Their accepted work descriptions remain:

- C01 corrects R01–R04 at fixture surfaces only: consistent duplicate-reference behavior; honest uncertain outcome through cleanup; field constraints under actual owners; corrupt persisted status translated into declared failure. Preserve selected UUID/transaction rules. Reproduce first and verify allowed/rejected/repeated/combined failures against disposable actual storage. If satisfying the fix requires changing an existing standard, stop that portion for its owner; do not change meaning to make a test green.
- C02 fixes R06 at catalog validation and meaningful regressions: malformed/absent/wrong-type native IDs, existing/missing catalog paths, controlled nonzero diagnostics and no output on failed generation. No schema/framework rewrite.
- C03 adds concise optional aid prompts for selected practice/standard owner IDs or sections, immutable revision, covered scope, prerequisites, evidence/gaps/deviations. It does not impose a universal record format or activate any selection.

Codex independently reviews each bounded implementation. Separate corrective effects from guide-reading effects in the matched comparison. Neither these merges nor the root assignment releases a dependent content owner or accepts a new prescription.

### Deferred decisions — exact source evidence and designs still required

At the proposal subject, H01 was held for exact wording, legitimate exceptions and approval. The existing authority/refresh/recovery guidance remained in effect meanwhile; no universal full-rebuild guarantee was proposed.

At the proposal checkpoint, H09–H14 required source-level asset/requirement reconciliation under the existing ledger and separate content owners. In particular, no generator-only migration policy, fixed role roster, required CI provider or automatic contract engine is approved by this packet. Existing selected standards remain intact. DACE-07 recommendations map consolidation candidates to DACE-04/05/06; similarity alone cannot authorize deleting them.

**Current disposition (2026-12-03):** Craig [explicitly approved](https://github.com/craigholland/craig_architecture/issues/2#issuecomment-7393100823) the two exact [A/H01 and B/H13 additions](https://github.com/craigholland/craig_architecture/issues/2#issuecomment-7392917356). [A/H01](../Authoritative/Canon/Persistence/state-ownership-and-projections.md#state-recovery-limits-honestly), merged in PR #27, is a qualified rebuildability preference, with actual recovery limits and exceptions. [B/H13](../Authoritative/Canon/Supplements/Python/orm-and-migrations.md#selectable-generated-revision-origin-policy), merged in PR #28, is a selectable generator-origin policy for an explicitly bound migration scope, not a blanket mandate. The core, ontology and existing selected standards remain unchanged. This later decision is limited to the two exact approved additions; it does not retroactively change the proposal subject.

## Sequencing

1. Finish all eight baseline attempts without coaching repairs; record actual checks, quality scores, reading estimates and limitations. Preserve prior evidence and guide bytes.
2. Independently review the concrete G3 proposal and baseline method/results within exposed context/isolation limits. Resolve author errors; retain material objections.
3. Present only the ready subset with evidence and clearly identified deferred dependencies. Craig approves reserved changes and releases exact work scope; elapsed time or silence is not approval.
4. Dispatch coherent nonoverlapping PRs after their actual dependencies. DACE-09 audits each increment; G4–G7 and later merge/release gates continue.

## Risks And Unknowns

- A friendly introductory sentence can still alter apparent applicability. Preserve exact owner meaning and explicitly distinguish selective practice use from formal conformance.
- An omnibus G3 approval would obscure incomplete historical recovery or pending consolidation analysis. Stage decisions rather than infer blanket authority.
- Baseline reading includes discovery overhead and failed reads; literal tokens are not provider totals. Do not claim measured improvement before comparable final trials.
- At the proposal checkpoint, DACE-07 and C03 satisfied only their delivery dependencies. Subsequent implementation retains separate review and approval boundaries.

## Exit Criteria

Each material decision has concrete wording, owner, consequences, dependencies and explicit disposition from its authority. Explanatory changes preserve that meaning and proceed under actual assignments. A/H01 and B/H13 are approved and implemented as noted above. The [practice source map](../Reviews/dace-05-practice-source-map.md) records treatment and limits for the remaining recovered practices; it does not grant broader adoption. This record grants no physical move, policy expansion, collection release or deployment.

## Related Artifacts

- [Umbrella #2](https://github.com/craigholland/craig_architecture/issues/2)
- [Architecture entry #11](https://github.com/craigholland/craig_architecture/issues/11)
- [Consolidation analysis #5](https://github.com/craigholland/craig_architecture/issues/5)
- [Fresh baseline #7](https://github.com/craigholland/craig_architecture/issues/7)
