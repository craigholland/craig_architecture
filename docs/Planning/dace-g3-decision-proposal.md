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

Make the next reserved decisions concrete before changing consumer instructions. This is a **proposal, not approval or implementation**. G2 already approves logical views and independent practice descriptions; it does not settle every blanket reading instruction, new preferred default or corrective release. The baseline and applicable review evidence determine when each row is ready for Craig. Do not hold unrelated authorized work behind an unnecessarily broad decision bundle.

## Inputs

- [G2 execution authority](dace-g2-execution.md), approved existing-path design and exclusive workstream owners.
- Root README Scope currently says: “Adoption starts with the active core profile” (links omitted here). Adoption/README currently says to read the ontology before interpreting a document as binding. LocalContracts/adoption-and-automation currently frames itself as implementation choices for the approved core and directs consumers to adopted ontology/binding conventions.
- Existing [core obligations](../Authoritative/Identity/core-profile-obligations.md), selected-standard owners, ontology and approval policy remain unchanged.
- [Preserved R01–R06](../Reviews/post-pass-a-independent-review.md) and [H01–H14 continuity](../Reviews/dace-g2-preservation.md). Discovery is not activation of a recovered rule.
- [Fresh DACE-11A assessment](../Reviews/dace-11a-baseline-trials.md): eight attempts, seven adequate results and one critical persistence failure. Separate-context design review and the [pre-intervention comparison addendum](dace-comparison-addendum.md) accompany ready subsets. Dot's corrected DACE-07 PR #21 is technically approved after provenance recheck; merge/integration remains pending. Dependent canon/practice consolidation is not ready merely because the introduction is ready.

## Proposed Work

### G3-A — Consumer entry and formal-adoption boundary

Recommend approving the following exact direction for **DACE-03's root entry only**. Preserve the owning core/ontology/policy statements; change routing/application explanations only within this boundary. DACE-06 coordinates governance review but receives no editing ownership over Adoption/README. DACE-05 retains that bridge/practice path; the separate wording candidate below waits for its DACE-07/C03 dependencies and a single named implementer.

Proposed root introduction:

> Craig Architecture helps teams make important rules, responsibilities and boundaries clear while keeping software practical to build and easy to change. Build dirty in a clean way: use enough structure to preserve meaning and safe change, and strengthen it as understanding grows.
>
> Start with the architectural principles for the overall approach, or choose a practice that solves your current problem. Practices and technology conventions state their own scope and prerequisites. Using one practice does not by itself claim formal Craig Architecture conformance.
>
> For formal adoption, start with the active core profile and approved selection/version policy. Record the immutable guide revision, scope, accountable owner, applicability and honest gaps. The collection has no assigned release version. Broader practices apply when their stated scope and project selection make them applicable.

The final implementation uses direct existing local links. A short entry cannot replace the actual requirement owners or claim whole-system guarantees. The root remains at its current path and retains ontology metadata/body structure.

Deferred Adoption/README routing clarification for **DACE-05**, not part of an independent root-only G3-A release:

> To use an individual practice, read its owning explanation, genuine prerequisites and your project's applicable local contracts. Related links provide context; they do not automatically select other practices or expand your scope. Before treating a document as binding, understand its declared class, status, scope and authority using the linked ontology. For formal core adoption, apply the existing core obligations, including the adopted documentation ontology, and record the exact revision, scope and gaps.

This candidate preserves the ontology-before-binding instruction rather than silently waiving it. The proposed change separates using an idea from interpreting a prescription as an adopted binding rule. A project already bound to an applicable rule cannot shed that obligation by renaming its work “selective adoption.” Independent consumers do not gain permission to claim a selected standard while ignoring its prerequisites or constraints. DACE-05 owns all G3-B/G3-C and this candidate's edits to the bridge in one coordinated PR after its dependencies; no narrow governance edit bypasses them.

### G3-B — Proportionate independent local-contract route

Recommend adding the following clarification to the existing LocalContracts adoption explanation under DACE-05 ownership, after C03 and its applicable design review:

> A project can use local AI contracts as an independently useful practice. Inspect a coherent source area, name its actual owner, rules, dependencies, public surfaces, gaps and runnable checks, and maintain those facts as code changes. Use the project's adopted documentation conventions. Formal Craig Architecture core adoption additionally carries the existing core ontology and binding obligations; a local-contract pilot alone makes no core-conformance claim. A selected practice still retains its own stated meaning and prerequisites.

Keep existing contract-discovery, reconciliation, trust and verification details. Do not require a contract per folder, an executable Markdown runner, a universal contract schema, an entire application architecture or a new binding format. This proposed clarification must be checked against all linked owner pages; it does not authorize deleting scoped safeguards. Content editing waits for #13's actual dependencies, including DACE-07 analysis and C03.

### G3-C — Layer/practice descriptions and route implementation boundary

Recommend using the approved G2 table in the existing Adoption/README: name/problem, owner, nature, adoption relationship, technology scope and genuine prerequisites. Keep those three descriptions independent. Do not add metadata fields, classes, per-practice profiles, a resolver or a mandatory downstream table. Formal conformance and deviation routes remain visible alongside ordinary practice discovery.

DACE-08 may propose essential/conditional/deeper routes for the frozen eight tasks after baseline, using actual owners and examples. Do not make every metadata-related link a reading dependency. A route cannot waive an applicable standard, contract or authorization. Concrete detailed practice additions and consolidations still wait for their source/review and correction dependencies; G3-C does not approve them wholesale.

### G3-D — Bounded corrective implementation release

After baseline attempts and review, recommend explicitly releasing C01/#8, C02/#9 and C03/#10 with the existing issue acceptance conditions:

- C01 corrects R01–R04 at fixture surfaces only: consistent duplicate-reference behavior; honest uncertain outcome through cleanup; field constraints under actual owners; corrupt persisted status translated into declared failure. Preserve selected UUID/transaction rules. Reproduce first and verify allowed/rejected/repeated/combined failures against disposable actual storage. If satisfying the fix requires changing an existing standard, stop that portion for its owner; do not change meaning to make a test green.
- C02 fixes R06 at catalog validation and meaningful regressions: malformed/absent/wrong-type native IDs, existing/missing catalog paths, controlled nonzero diagnostics and no output on failed generation. No schema/framework rewrite.
- C03 adds concise optional aid prompts for selected practice/standard owner IDs or sections, immutable revision, covered scope, prerequisites, evidence/gaps/deviations. It does not impose a universal record format or activate any selection.

Codex reviews bounded implementation PRs. Dot remains the intended implementation engineer after a fresh context/claim is established. Release of corrections is distinct from merge, publication or approval of later content consolidation. Record correction-only effects separately from guide effects; retain the frozen trial projects for matched comparison.

### Deferred decisions — exact source evidence and designs still required

H01's rebuildability preference is not a universal full-rebuild guarantee. Current guidance requires honest authority/refresh/recovery descriptions and states limits. DACE-04 should present an exact proposed preferred default, legitimate exceptions and effect on existing scope before seeking approval. Retain current meaning meanwhile.

H09–H14 require source-level asset/requirement reconciliation under the existing ledger and separate content owners. In particular, no generator-only migration policy, fixed role roster, required CI provider or automatic contract engine is approved by this packet. Existing selected standards remain intact. DACE-07 recommendations map consolidation candidates to DACE-04/05/06; similarity alone cannot authorize deleting them.

## Sequencing

1. Finish all eight baseline attempts without coaching repairs; record actual checks, quality scores, reading estimates and limitations. Preserve prior evidence and guide bytes.
2. Independently review the concrete G3 proposal and baseline method/results within exposed context/isolation limits. Resolve author errors; retain material objections.
3. Present only the ready subset with evidence and clearly identified deferred dependencies. Craig approves reserved changes and releases exact work scope; elapsed time or silence is not approval.
4. Dispatch coherent nonoverlapping PRs after their actual dependencies. DACE-09 audits each increment; G4–G7 and later merge/release gates continue.

## Risks And Unknowns

- A friendly introductory sentence can still alter apparent applicability. Preserve exact owner meaning and explicitly distinguish selective practice use from formal conformance.
- An omnibus G3 approval would obscure incomplete historical recovery or pending consolidation analysis. Stage decisions rather than infer blanket authority.
- Baseline reading includes discovery overhead and failed reads; literal tokens are not provider totals. Do not claim measured improvement before comparable final trials.
- Dot's corrected PR #21 is technically approved; actual merge/integration and remaining C03/source-design dependencies are separate. Technical approval alone does not release dependent content implementation.

## Exit Criteria

Each ready decision has concrete wording/scope, retained requirement owner, evidence, reviewed consequences, dependencies and Craig's explicit disposition. Deferred decisions remain visibly deferred. No proposal appears in consumer guidance until approved and implemented by its assigned owner. No physical move, core change, ontology change, mandatory optional practice, merge or release follows from this draft.

## Related Artifacts

- [Umbrella #2](https://github.com/craigholland/craig_architecture/issues/2)
- [Architecture entry #11](https://github.com/craigholland/craig_architecture/issues/11)
- [Consolidation analysis #5](https://github.com/craigholland/craig_architecture/issues/5)
- [Fresh baseline #7](https://github.com/craigholland/craig_architecture/issues/7)
