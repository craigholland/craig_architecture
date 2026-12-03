---
id: craig-architecture-dace-execution-plan
title: DACE Approved Issue Structure and Gated Execution Plan
summary: Record the approved issue structure, G2 logical organization, baseline and preservation execution, exclusive ownership and subsequent gates.
doc_class: planning
template_refs:
  metadata: base_metadata@1.0.0
  content: planning_content@1.0.0
status: active
created: '2026-12-03'
last_reviewed: '2026-12-03'
owners:
- craig-holland
tags:
- dace
- decomposition
- gates
related:
- DACE-master-specification.md
- ../Reviews/dace-01-baseline.md
- ../Reviews/post-pass-a-independent-review.md
- ../Authoritative/Identity/approval-and-deviation-policy.md
- ../Authoritative/Canon/Planning/decomposition-and-sequencing.md
- dace-issue-register.md
- dace-02-information-architecture.md
- dace-g2-execution.md
supersedes: []
---

# DACE Approved Issue Structure and Gated Execution Plan

## Objective

Simplify finding, understanding and correctly applying Craig Architecture. Craig approved G2 Option A on 2026-12-03: logical reorganization at existing paths. DACE-02 is complete; fresh baseline trials and continuous preservation are active, with consolidation analysis authorized for a bounded Dot assignment. The [G2 execution record](dace-g2-execution.md) records current scope and delivery limits. The [issue register](dace-issue-register.md) retains the original registration snapshot. The corrected [master specification](DACE-master-specification.md) owns DACE intent within its approved scope. Existing authoritative decisions continue to govern architectural meaning; subsequent content/corrective implementation remains gated.

## Inputs

- Craig's 2026-12-03 approval of the seven recommendations and G0-only authorization.
- Craig's subsequent explicit G1 approval of the baseline/issue structure, issue creation and DACE-02 design; no broader execution is inferred.
- Craig's later explicit authorization on 2026-12-03 to push unpublished preparation/design work and open a pull request. This grants Git/PR publication, with G2, merge and substantive implementation still gated.
- Craig's subsequent formal G2 approval and execution authorization: complete DACE-02; execute DACE-11A before intervention; begin continuous DACE-09; authorize DACE-07 analysis; prepare material G3 decisions. PR #19 is now merged; no later merge or release authority is inferred.
- [Read-only baseline and actual counts](../Reviews/dace-01-baseline.md), [native measurement evidence](../Reviews/dace-assets/baseline.json), [preservation witness](../Reviews/dace-assets/preservation.json) and [baseline checks](../Reviews/dace-assets/baseline-checks.json).
- [Preserved R01–R06 findings and fresh reproductions](../Reviews/post-pass-a-independent-review.md).
- Existing core/profile/version/approval/ontology owners, local contracts and tools. No selected-standard activation, new ontology class, runtime or project directory layout follows from this proposal.

## Proposed Work

### Approved umbrella issue

**[DACE — Simplify architecture consumption while preserving knowledge and compatibility](https://github.com/craigholland/craig_architecture/issues/2).** Track G0–G7, dependencies, one implementation owner per authoritative document, historical preservation, decisions and honest evidence. The parent carries a self-contained execution brief and exact approved input identities, rather than copying the full master or supplying an alternative requirements owner. Craig has now explicitly authorized Git/PR publication of the preparation/design package; collection publication and later implementation retain their separate gates.

### Common child-issue contract

Each approved child below carries the DACE parent/master brief; objective and scope, listed source/target surfaces, dependencies, candidate engineer/accountable reviewer, acceptance checks, approval gate and coherent PR deliverable. All exclude unrelated changes, new core/normative meaning without approval, release assignment/publication and competing edits to another owner's documents. Conditional technology/example choices stay optional. Candidate responsibilities are not active dispatches or delegated architectural authority. The issue register supplies exact numbers, native relationships and current execution status.

| Approved child | Objective, source → intended deliverable | Candidate responsibility / dependencies | Acceptance, verification and PR boundary |
| --- | --- | --- | --- |
| DACE-01 — Inventory and baseline | Pinned existing Git tree → new maintainer counts, duplicates, eight static task reading sets, coverage/limits and preservation evidence. | Codex; G0 complete and accepted at G1; issue #3 closed. | Reproducible full-commit/blob/hash inventory; no baseline file changed. Existing checks recorded; estimates distinguished from actual trials. Handoff these records, no consumer PR/move. |
| DACE-02 — Information architecture comparison | Existing task routes, class regions, selected-practice boundaries, export/profile/tool bindings → logical-first target map and alternatives. | Codex lead; issue #4 complete with Craig's G2 approval of Option A. | Comparison and existing-path ownership map accepted. Physical movement remains separately gated; material content/applicability decisions proceed to G3. |
| DACE-03 — Architecture at a glance | Root README, docs task navigation, architecture principles → concise introductory experience at existing paths initially. | One named implementer, candidate Dot; G2/G3 and baseline trials. | A newcomer can explain philosophy, modular adoption versus core, and next route in 5–10 minutes; no historical/governance reading prerequisite. Validate links, scope and quality/reading-cost observations. Bounded content PR. |
| DACE-04 — Canon content | Architecture, DomainModeling, Persistence, IdentityAndAuthority → approved consolidated/clarified concept owners. | Assigned canon-content owner, candidate Dot; G2/G3, DACE-07 recommendations and relevant corrections. | Preserve technical depth, H02–H07 meanings and optional/core distinction; every affected requirement mapped. Source/destination review and applicable document/example checks. Content PRs by coherent concept; no parallel migration edits. |
| DACE-05 — Modular practice library | Existing supplements, local contracts, agentic/planning/verification practices → concise catalog and practical explanations. | Assigned practice-content owner, candidate Dot; G2/G3, C03 and baseline trials. | Separate nature, adoption relationship and technology scope using minimal prose/tables/existing metadata. Named prerequisites, examples and verification; no new ontology/resolver. Independent-practice adoption case passes without unrelated selection. Bounded practice PRs. |
| DACE-06 — Governance accessibility | Identity/Adoption/Ontology and maintainer routes → agreed maintenance separation with explicit adopter paths. | Assigned governance-organization owner, candidate Codex; G2 and approval review as needed. | Preserve core, applicability, conformance, deviations and standards decisions as accessible adopter routes. Move no file without compatibility decision. Check both ordinary practice and formal adoption journeys. Scoped organization/navigation PR. |
| DACE-07 — Consolidation analysis and conventions | Baseline duplicate groups, summaries, task reading sets → recommendations and reusable concise authoring conventions. | Analysis owner, candidate Dot; G1; no competing content ownership. | Rank useful versus wasteful repetition; preserve local invariants; analyze semantic overlap rather than infer deletion from similarity. Report whole-task effects. Analysis PR only; DACE-04/05/06 owners apply accepted recommendations. |
| DACE-08 — Task navigation and reading routes | Existing docs/README topic routes and metadata → essential/conditional/deeper-reading routes; machine manifests only if justified. | Assigned route-content owner, candidate Dot; G2/G3 and content-owner map. | Eight representative routes with actual prerequisites; optional local contracts identified; no entire-repository prerequisite or duplicate normative source. Validate links and task-quality coverage. Coordinate physical link changes through DACE-10; bounded navigation PR. |
| DACE-09 — Preservation and historical traceability | Existing 395 source rows, prior reviews and H01–H14 → additive requirement/path mappings and per-increment audits. | Codex preservation lead; starts G0 and continues through every gate. | Preserve original source IDs/dispositions/subjects, all prior evidence and normative-strength decisions. Reconcile remaining H01/H09–H14 without automatic adoption. Separate current destinations from historical statements. Evidence PRs; no competing source-content edits. |
| DACE-10 — Migration and integration | G2-approved map plus content/navigation PRs → integrated logical restructuring; physical movement only under explicit decision. | Codex integration lead; G2–G5 and dependent content/correction checks. | One owner per affected file, atomic link/catalog/profile/tool reconciliation where needed, additive path mapping and rollback plan. Complete assembled diff review and clean consumer export/verification, without rewriting historical evidence. Bounded migration PRs, not one omnibus rewrite. |
| DACE-11A — Fresh baseline trials | Frozen eight task objectives/rubrics and pinned original guide/project inputs → baseline observations before any intervention. | Designated fresh trial actors under approved assignments; after G1 approval, before C01/C02/C03 or content/navigation changes. | No prior chats/memory/expected answers; record model/version/settings, tools, fixture pin, prompts, read traces/repeats, outputs, checks and quality scores. No claim from static estimates or old WP13 trials. Evidence-only PR. |
| DACE-11B — Matched final trials | Same frozen tasks/rubrics and comparable agent/project conditions → final paired quality/efficiency assessment. | Fresh trial actors; after DACE-10 integration and preservation checks. | Report per-task completion, invariants, errors/escalations, overengineering and read costs; record model/fixture drift. Do not attribute cross-model changes to docs. Critical quality regression blocks a claimed task improvement. Evidence-only PR for G6. |
| DACE-12 — Integrated assessment | Original baseline, all decisions/mappings/PR checks and paired trials → readiness and limits for Craig. | Codex; G5/G6. | Compare exact original/final subjects, changes in knowledge/adoption/compatibility/quality/reading cost and open findings. Craig accepts at G7; no release label, merge/publication or production certification. Assessment PR. |
| DACE-C01 — Fixture corrections, R01–R04 | Current memory/domain/ORM/repository/transaction contracts → bounded behavior/error/cleanup corrections and regressions. | Candidate Dot, Codex technical review; explicit corrective authorization after baseline trials. | First reproduce each defect. Resolve uniqueness substitution, constraint ownership, corrupt-status translation and primary uncertainty during cleanup failures. Test allowed/rejected/repeated/combined-failure paths with actual temporary DB; preserve namespaces/identities/standards. Fixture-only coherent PR, no directory reorganization. |
| DACE-C02 — Catalog validation, R06 | tools/doclib.py validation/catalog and regressions → controlled malformed-native-ID diagnostics. | Candidate Dot, Codex review; explicit corrective authorization after baseline trials. Prerequisite for dependent migration-validation claims. | Test absent, malformed and wrong-type native IDs on relevant library/CLI paths, including an existing catalog. Check must return a controlled nonzero result without traceback; failed generation writes nothing. No schema change or broad tool rewrite. Focused tool PR. |
| DACE-C03 — Selected-standard binding prompts, R05 | templates/project-binding.md and relevant adoption examples → concise standard/practice selection prompts. | Candidate Dot, Codex review; explicit corrective authorization after baseline trials; before DACE-05 acceptance. | Name IDs/revisions/scope, genuine prerequisites and gaps/deviations without making a universal format or selecting standards by implication. Review current normative owners and run document/adoption checks. Focused aid PR. |

### Ownership and coordination

The row names a responsibility owner, not automatic authority over every linked file. Before dispatch, record each affected authoritative path and its single implementation owner in the child issue. DACE-08 and DACE-10 request coordinated changes rather than independently editing another workstream's content. An ownership transfer occurs explicitly at a PR boundary; overlapping PRs on the same authoritative file do not proceed without coordination. Independent analysis can run in parallel on pinned inputs. The integration lead remains accountable for assembled behavior and authority boundaries.

### Comparison protocol proposed for review

The [eight frozen static objectives](../Reviews/dace-assets/baseline.json) supply initial reading routes and invariant prompts, not full executable trial fixtures. DACE-11A must finish exact task fixtures, expected observable outcomes and blind scoring before trial execution; record a content hash of that protocol. Trial implementers receive only the clean task/project/guide bundle, not the answer rubric. Each task runs in a fresh context against baseline and final guide subjects under matched model/version/settings, tool access and resource bounds. If more than one model is used, compare matched pairs within each model rather than mix their scores. Record repetition/sample limits rather than claim statistical significance from one run.

Quality and efficiency remain separate: completion/pass/fail and severity-weighted findings, critical invariants, failure cases, contract respect and unnecessary abstraction; then unique and cumulative documentation tokens, repeated material, navigation steps and elapsed time. Include navigation/metadata/conditional prerequisites actually consumed and relevant local project contracts. Keep document-token estimates separate from model-reported usage and hidden/system/tool overhead not observed. Failed tasks remain in the report; do not improve averages by excluding them. A critical invariant violation or quality regression blocks claiming that task improved. Set concrete baseline-informed comparison thresholds before any intervention; raw reductions alone do not establish success.

## Sequencing

1. **G0, complete:** corrected specification, preserved/reproduced R01–R06, pinned inventory and proposed issues. The exact approved preparation is preserved in local commit `9a5ea9f68c693e7d2683c8a5ca22b4d3e8098b9d`; its G0 evidence retains its original subject.
2. **G1, accepted:** Craig approved the baseline/issue structure and authorized issue creation and DACE-02 design. The parent/16 children exist; earlier registration evidence retains that subject.
3. **Before intervention:** DACE-11A captures clean baseline behavior. DACE-02/07 can analyze immutable inputs meanwhile; DACE-09 audits continuously. Baseline tasks can expose existing defects; do not silently fix baseline inputs or discard failures.
4. **G2, approved:** Option A uses four logical layers at existing paths/IDs. DACE-11A and continuous DACE-09 are released; DACE-07 may analyze without competing edits. Any physical move still requires an explicit compatibility decision with demonstrated benefit. No approval follows from the illustrative numbered tree. See the [current execution record](dace-g2-execution.md).
5. **Bounded corrections and G3 design:** implement only authorized C01/C02/C03 and relevant layer/practice choices. Keep correction-only comparisons distinguishable from documentation effects where they affect trial fixtures; record unchanged versus corrected local-project inputs explicitly.
6. **G4/G5:** content owners deliver coherent increments; DACE-10 integrates the approved map, routes and mechanics with per-increment preservation/checks. Meaning changes follow actual approval policy.
7. **G6/G7:** run matched final trials and assess all deltas, open findings and limitations; Craig reviews/accepts. Release assignment/publication remains separately unauthorized.

## Risks And Unknowns

- Logical organization is the approved initial approach; there is no approved physical movement.
- Three million literal repository tokens include native evidence payloads; they are not the ordinary consumer reading requirement. The Markdown/task baseline is the relevant initial comparison.
- The frozen protocol supplies local fixtures/contracts and observed read logging; actual trial results and model-version exposure limits must be reported separately from the static estimates.
- If fixture corrections affect the same project inputs used in baseline/final trials, separate the correction effect or retain a compatible fixed task fixture; do not credit code fixes as documentation efficiency.
- Original full ChatGPT review execution/severity is not available in the recovered recap; later author probes and recommendations are labeled separately.
- New shared prescriptions recovered from H01/H09–H14 may need G3 decisions. A historical source assessment does not activate them.
- Dot's corrected PR #21 for #5 is technically approved after provenance recheck; Owner-authorized merge/integration remains pending. That analysis is distinct from the eight fresh Codex trial actors and does not establish a general dispatch capability. Subsequent content/corrective execution and approvals remain explicit.

## Exit Criteria

The G0/G1 handoffs are accepted and DACE-02 is complete at G2. The current increment records approval, fresh baseline outcomes, continuous preservation and bounded analysis handoff, then presents material G3 choices. No baseline implementation or authoritative file changes are implied. Craig can assess the next scope without reconstructing earlier chats.

For later initiative completion: all approved workstreams and findings have explicit dispositions, historical meaning/compatibility are preserved, quality does not regress, task consumption improves under the agreed comparison and Craig accepts G7. This exit statement does not authorize subsequent work.

## Related Artifacts

- [Master](DACE-master-specification.md)
- [Baseline findings](../Reviews/dace-01-baseline.md)
- [Corrective findings](../Reviews/post-pass-a-independent-review.md)
- [Approval policy](../Authoritative/Identity/approval-and-deviation-policy.md)
