---
id: craig-architecture-dace-02-information-architecture
title: DACE-02 Logical-First Information Architecture Proposal
summary: Compare logical and physical organization and propose existing-path navigation, content ownership and a gated migration sequence for G2 review.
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
- information-architecture
- g2-proposal
related:
- DACE-master-specification.md
- dace-execution-plan.md
- dace-issue-register.md
- dace-02-path-map.json
- ../Reviews/dace-01-baseline.md
- ../Reviews/dace-assets/analyze_information_architecture.py
- ../Authoritative/Identity/repository-authoring.md
- ../Authoritative/Canon/Adoption/consumer-snapshots.md
supersedes: []
---

# DACE-02 Logical-First Information Architecture Proposal

## Objective

Recommend a documentation organization that makes useful architecture easier to discover and apply while preserving current identities, paths, approved meaning and evidence. This is the design deliverable for [DACE-02 #4](https://github.com/craigholland/craig_architecture/issues/4), under [umbrella #2](https://github.com/craigholland/craig_architecture/issues/2). Craig formally approved **G2 Option A** on 2026-12-03; DACE-02 is complete. The [execution record](dace-g2-execution.md) records approval and bounded next steps. The comparisons below retain their design subjects; approval is not evidence that content was implemented. Physical movement and material G3 choices remain separately gated.

Recommend **Option A: logical reorganization at existing paths**. Improve the initial experience and task/practice routes; retain existing owned technical pages and the ontology's class-bearing regions. Introduce no numbered directory tree, additional document classes, required metadata dimensions, per-practice profile framework or manifest resolver. Reconsider a particular physical move only when evidence demonstrates a benefit that existing-path navigation cannot achieve.

## Inputs

- [DACE master](DACE-master-specification.md), [approved issue structure](dace-execution-plan.md), [actual issue register/G1 scope](dace-issue-register.md) and Craig's explicit logical-first/compatibility constraints.
- Main `210a98b3eb50a3675b4005881c3825835dcdc905`, freshly verified before issue creation; accepted preparation preserved in local commit `9a5ea9f68c693e7d2683c8a5ca22b4d3e8098b9d`.
- [G0 baseline](../Reviews/dace-01-baseline.md): 296 tracked files, 187 Markdown, 258,553 estimated Markdown tokens; ordinary task routes and maintainer payload are measured separately.
- Actual root/task/topic/adoption/supplement routes, [authoring/class-region binding](../Authoritative/Identity/repository-authoring.md), [consumer export boundary](../Authoritative/Canon/Adoption/consumer-snapshots.md), `tools/doclib.py`, `tools/adoption.py`, `tools/source_ledger.py`, `profiles/core.json` and existing catalog/source records.
- [Complete native path/ownership and comparison map](dace-02-path-map.json). It covers all 296 baseline files, including all 187 Markdown documents, with exact source blobs/hashes and one owner-workstream field per path. New preparation outputs are outside that baseline.

## Proposed Work

### Compare the alternatives before moving files

The read-only analysis resolves 2,233 supported Markdown/metadata-related reference occurrences between baseline files. It evaluates literal relative paths after hypothetical moves, without moving or rewriting any source. Counts omit other native JSON pointers, code-encoded references, external HEAD links and runtime dependencies; they are a measured boundary, not a complete migration estimate. Fragments remain attached, but no heading consolidation/re-slugging is simulated.

| Alternative | Existing files moved | Measured references needing repair | Source Markdown affected | Files lost by unchanged consumer selector | Reader benefit / cost |
| --- | ---: | ---: | ---: | ---: | --- |
| A — Logical views at current paths | 0 | 0 from path moves | 0 from path moves | 0 | Directly targets discovery and adoption with minimal compatibility cost. Content/navigation edits still need review and checks. Recommended. |
| B — Move only the Python guide to a numbered engineering directory | 5 | 47 | 12 | 5 | More visually explicit technology grouping; no demonstrated task benefit over the existing Python route. References/export binding would need deliberate repair. Not recommended initially. |
| C — Implement a concrete numbered physical interpretation across the collection | 211, including 138 Markdown | 1,219 | 172 | 103 | Directory names expose the conceptual layers, but introduce broad reference, class-binding, profile/export and evidence-location work without demonstrated comprehension gains. Not recommended. |

Option B maps `docs/Authoritative/Canon/Supplements/Python/**` to `docs/04-engineering/languages/python/**`. Option C maps architecture/domain/persistence/authority to numbered architecture topics, engineering practices to numbered engineering topics, adoption/ontology/Identity to numbered governance, and maintainer planning/reviews/studies to `maintainer/**`. The exact hypothetical maps are retained in the native evidence. These are **comparison scenarios**, not selections or actual migrations. Both preserve document IDs in the simulation; the reference/export costs remain despite stable IDs.

The comparison does not show that file movement is inherently wrong. It shows no present reason to pay these costs before testing logical navigation. No before/after agent success, task savings or final token reduction is claimed at design time.

### Four reader layers using the current physical tree

Keep the existing ontology-oriented storage organization:

```text
README.md                              architecture at a glance
docs/README.md                         task-oriented navigation
docs/Authoritative/Canon/               owned explanations and practice guidance
docs/Authoritative/Identity/            approved decisions and repository bindings
docs/Planning/, docs/Reviews/, docs/studies/  maintainer execution and evidence
examples/, templates/, profiles/, tools/    existing supporting surfaces
```

The four layers are views over that tree, not new authority compartments. A page can link between views without acquiring a second requirement owner.

| Layer | Proposed reader entry / content home | Result and ownership |
| --- | --- | --- |
| L1 — Architecture at a glance | Root `README.md`; `docs/README.md` for the next task | A concise philosophy/mental model, independent-practice versus formal-core distinction and one next action. Root introduction belongs to DACE-03; task navigation to DACE-08. Avoid two repeated introductions. |
| L2 — Architectural canon | Existing Architecture, DomainModeling, Persistence and IdentityAndAuthority topics | Canonical meaning, rationale, invariants and tradeoffs remain at their current IDs/paths. DACE-04 owns approved content improvements; no common application hierarchy is introduced. |
| L3 — Practices and implementation | A practice-discovery section in the existing Adoption/README; current LocalContracts, AgenticDevelopment, Planning, Verification/CI/RepoManagement and Supplements topic homes | The discovery table identifies actual practice owners and genuine prerequisites. It owns navigation, not duplicated requirements. DACE-05 owns that catalog section and practice content; topic/home relationships remain explicit. |
| L4 — Governance and maintenance | Existing Identity, Adoption, Ontology and profiles; existing maintainer plans/reviews/studies | Formal adoption routes retain core/applicability/conformance/deviation/version information. Maintainer execution/research stays outside ordinary task routes. DACE-06 coordinates adopter-governance organization; DACE-09 preserves historical records. Reserved decisions remain Craig's. |

Adoption/README is a bridge: one content owner, with a concise practice catalog and a clearly separate formal-adoption route. It does not replicate core obligations or replace practice owners. If the resulting bridge becomes unwieldy, a focused discovery page can be proposed later with an explicit measured need; a new directory or catalog system is not a prerequisite.

### Onboarding and task navigation design

The root introduction should answer what Craig Architecture offers, the build-dirty-in-a-clean-way philosophy, the difference between borrowing an idea and claiming core conformance, and where to start. It should be understandable in 5–10 minutes. Preserve short, relevant trust/applicability cues; do not force every reader through maintainer history or a complete governance tour. The existing core still governs every actual conformance claim.

`docs/README.md` should route by an engineering objective into the relevant owners. Each route identifies essential reading, genuine conditional branches, a useful example and project-local contracts to inspect. Related links remain optional context unless their scope makes them a genuine prerequisite. No automatic transitive reading of every metadata-related edge is introduced.

| Task | Proposed route shape at existing paths | Critical information retained |
| --- | --- | --- |
| Understand the philosophy | Root introduction → architecture principles if needed; formal-adoption branch only when seeking conformance | Ownership/boundaries, proportionate structure and the adoption/conformance distinction. |
| Design a small application/component | Architecture task route → boundaries/components plus relevant domain concepts; local project contract | Actual owners, source dependency direction, external translation, behavior and invariants. |
| Implement Python behavior | Python route → selected implementation standard and actual domain owner; packaging/model pages when implicated | Native type/error/Protocol ownership, absolute imports, meaningful docs and explicit wiring. |
| Add persistence | Storage contract owner → selected identity/transaction rules; ORM mapping only for that stack | Independent stable identities when selected, atomic participation, read/external-I/O/fresh-state boundaries and uncertain outcome. |
| Adopt local AI contracts | LocalContracts route → format/ownership scope and useful aid; reconciliation/trust material as the task requires | Coherent coverage, inherited rule owners, current facts and honest runnable verification. No accidental Hexagonal Architecture selection. |
| Review a change | Affected owners/local contracts → relevant evolution/assembled-review and proof-scope guidance | Real callers, failure cases, independent review limits and assembled behavior. |
| Plan a schema change | Schema evolution → chosen identity rules and actual stack/migration aid | Existing identity/data retention, compatibility, actual operation authority and tested recovery. |
| Organize agent work | Workflows/contributor-authority → real protocol/handoff and chosen runtime/capacity branches | Assignment/accountability, explicit authority, useful handoff and runtime-selection limits. |

These are design routes, not permission to skip an existing applicable prerequisite. Their exact essential/conditional sets must be reconciled by the owning content workstreams and checked by matched fresh-context trials. G3 must review any proposed change to a current blanket reading instruction or applicability statement rather than silently classify it as editorial.

### Lightweight practice discovery and adoption

Use one concise navigation row per independently useful practice or standard. The row gives name/problem, canonical owner ID or section, **practice nature**, **adoption relationship**, **technology scope**, genuine prerequisite and a direct implementation/example route. A Python convention can be independently adoptable, Python-specific and an implementation convention simultaneously. These are descriptions in the existing document, not new mandatory frontmatter fields or a classification service.

Examples of intended catalog treatment:

| Practice | Nature | Adoption relationship / actual prerequisite | Technology scope | Existing owner |
| --- | --- | --- | --- | --- |
| Hierarchical local AI contracts | Engineering practice | Independently useful; needs a coherent project scope/rule owner, not a whole application architecture | Language-agnostic | Architecture/LocalContracts/local-contracts.md and its existing aid |
| Native semantic-type ownership | Architectural principle | Applicable to meaningful reusable application concepts; private execution state remains bounded | Language-agnostic | DomainModeling/semantic-type-ownership.md |
| Python ownership/import/documentation conventions | Engineering standard | Explicit selection over a stated source scope; relies on the named semantic owners | Python | Supplements/Python/implementation-standard.md |
| Record Identity Standard | Engineering standard | Explicit selection over persistent application records; does not require DDD or agent methodology | Language-agnostic, with selected mappings | Persistence/record-identity-standard.md |
| Transaction ownership and resource lifetime | Engineering standard | Explicit selection for covered operations; actual persistence resources and nesting/enforcement semantics must be bound | Portable rule, stack-specific mechanics | Persistence/transactions-and-concurrency.md, named standard section |
| Agent workflows and handoffs | Methodology / engineering practice | Needs actual scoped assignments and agreed protocol; no fixed provider/runtime | Language-agnostic | AgenticDevelopment/workflows.md and contributor-authority.md |

The binding identifies owner ID/section, immutable guide revision, covered source/record/use-case scope, chosen implementation, genuine prerequisites and actual evidence/gaps/deviations. R05's bounded prompt correction supports discoverability; no universal JSON binding or separate profile per practice is proposed. The core profile remains unchanged. The strict selected Record Identity Standard is retained whole; selection is not dilution.

### One implementation owner per path

The complete native map assigns each of the 296 baseline paths one coordinating workstream and a retained target path. It is **not a 296-file rewrite plan**, a dispatch to Dot or permission over reserved decisions. A path can be referenced/reviewed by several issues while only one owns an implementation change at a time.

| Surface | Coordinating implementation owner | Limits / handoff |
| --- | --- | --- |
| Root README / docs task navigation | DACE-03 / DACE-08 respectively | Distinct introduction and routing responsibilities. DACE-10 integrates mechanics without parallel edits. |
| Architecture/domain/persistence/authority concepts and associated domain aids/examples | DACE-04 | Portable meaning and relevant historical requirements preserved; content changes require their actual authority. |
| Practice topic homes, practice discovery in Adoption/README, agentic/planning/verification/supplement aids | DACE-05 | Own navigation versus canonical practice bodies distinctly; no separate competing catalog authority. |
| Remaining adopter-governance pages, ontology, Identity and profiles | DACE-06 as coordinator | Frozen/reserved decisions and core/profile/template meaning remain Craig's; no change planned merely to fit the views. |
| Historical planning/reviews/studies | DACE-09 as preservation custodian | Original bytes/subjects retained; additive mappings only. Custody does not authorize retrospective editing. |
| Python fixture / affected catalog-validator files / binding aid | DACE-C01 / C02 / C03 respectively | Corrections remain gated. A later practice-content change waits for accepted correction and explicit ownership transfer. |
| Generated catalog, tool/export mechanics and local contracts | DACE-10 | Derived generation only when inputs change; actual check/scope changes need contract reconciliation. No such changes are made in DACE-02. |

DACE-07 produces consolidation analysis and conventions; it receives no competing implementation ownership in this map. DACE-09 audits throughout; its eventual completion is not a global blocker for each content increment. An assigned engineer must be named at actual dispatch; workstream/candidate fields do not grant reserved authority or create an independent reviewer.

### Compatibility and tooling implications

| Current binding | Option A | If a physical move is later proposed |
| --- | --- | --- |
| Document IDs, supported Markdown references and fragments | Existing locations remain valid. Content/heading edits still need reference checks. | IDs alone do not repair literal paths. Inventory internal/current-HEAD/external consumers and fragment changes, supply compatibility mapping/stubs or an approved break. |
| Authoring binding and doclib class regions | Existing docs/Authoritative, Planning, Reviews, Exploratory and Releases regions remain coherent. | Numbered directories do not automatically become class regions. The current guard simply lacks those new roots; preserve intended class/placement checks through an explicit binding/test change, not false confidence from a green check. No new ontology class is necessary. |
| Catalog owner/schema and metadata-derived paths | Existing schema/owner retained; regenerate only after actual indexed metadata changes. | Update path ownership deliberately and verify derived lookup. Do not use catalog membership to activate a practice. R06's malformed-input defect remains separate corrective work. |
| adoption.py owner/policy/catalog constants and selected() export boundary | Existing core mapping and consumer selection remain intact. | A moved Canon/Identity file can disappear from selection or leave missing owner constants. Validate local closure, copied bytes, profile pointers and a new diagnostic export; do not silently broaden to maintainer content. |
| profiles/core.json exact owner/path/fragment mapping | No change. | Mechanical pointer changes still affect adoption resolution and need the correct compatibility/authority review; never change the ten/seven statements or collection version as a side effect. |
| Source-ledger location and destination/evidence validation | Existing 395 rows and locations remain unchanged. | source_ledger.py has a fixed ledger path, and native records reference current local destinations/evidence. Inventory those separately from Markdown. Retain historical identities/statements and add explicit current-location mappings; keep compatibility paths where the existing checks require them until an approved checker/schema transition. |
| Historical review/snapshot payloads | All original subjects, paths and hashes remain interpretable. | Never rewrite an old assessment to claim the new layout or alter a retained snapshot. Add location mappings with old revision/path, new revision/path, owner and approval. |

Pinned Git commit URLs and copied immutable snapshots retain their original paths at that pin. Compatibility risks primarily concern moving current paths, literal pointers and consumers switching revisions without a deliberate update. No redirect mechanism is supplied by the current tools; do not assume stable IDs or hosting will provide one. Diagnostic consumer export remains a technical closure check, not a release or conformance claim.

## Sequencing

1. **DACE-02, complete:** alternatives compared and existing owners/targets mapped without canonical editing, file moves or corrective implementation. All baseline files remain unchanged.
2. **G2, approved:** Craig selected Option A and its existing-path ownership/navigation arrangement. Any physical move requires its own justified migration/compatibility decision before execution. The [execution record](dace-g2-execution.md) records active baseline/preservation/analysis scope.
3. **Before intervention:** authorize/complete the frozen DACE-11A baseline protocol and trials. Design/read-only analysis can continue on pinned inputs; no fresh trial is claimed here.
4. **Scoped prerequisites:** authorize relevant C01/C02/C03 corrections and DACE-07 analysis. Keep code-fix effects separate from documentation comparison. C02 precedes migration-validation claims; fixture/binding corrections precede acceptance of the dependent example/adoption experience.
5. **G3 decisions and content increments:** DACE-03/04/05/06/08 owners propose actual prose/summary/routes and only justified consolidation. Suggested initial increments are root introduction; task/practice discovery; one end-to-end local-contract or Python practice route; then broader canon/practice consolidation. Each has its own diff, authority review, checks and rollback boundary.
6. **G4/G5 integration:** DACE-10 coordinates approved links/catalog/contracts/export mechanics; DACE-09 audits preservation in each increment. Option A's rollback is an ordinary content/navigation revert at stable paths. A later physical move must have an explicit compatibility inventory, redirect/stub or breaking transition decision, verified source/destination map and restoration procedure.
7. **G6/G7:** matched final trials compare successful application/invariants and context cost; assess limits/open findings and present final acceptance. No version assignment, merge, push or collection publication follows automatically.

## Risks And Unknowns

- G2 organization approval does not approve every later wording, mandatory-reading or applicability change. In particular, root Scope currently says adoption starts with the core profile, and Adoption/README asks readers to read the ontology before interpreting binding content. Concrete changes to those instructions must preserve formal conformance/trust semantics and receive the appropriate G3 review; no silent waiver is proposed.
- Zero move-related reference breakage does not mean zero delivery risk. Consolidating sections/headings can break fragments or hide critical local invariants even without renaming a file. Single owners and assembled semantic review remain necessary.
- Static duplicate counts are candidates, not deletion targets. Retain rollback-only, unknown-outcome, private-state, selected-identity and actual proof-limit details where their absence would mislead an implementer.
- The link comparison omits native/code/external references; it must not be advertised as a complete count of all consumers. The native scenario maps are hypothetical and not executed.
- The proposed practice catalog and route reductions have not been implemented or trialed. Actual correctness, token use, repeated reads and local-contract cost must be measured under the frozen protocol. No efficiency percentage is predicted.
- Gate/issue approval does not dispatch other actors or authorize source corrections, normative changes, new profiles/schema axes, publication or retirement of historical material.

## Exit Criteria

DACE-02's design deliverable supplies a logical-first recommendation; concrete comparison scenarios with measured compatibility costs; a complete existing-to-target/owner map; four reader layers and task/practice navigation; adopter versus maintainer governance boundaries; ontology/catalog/export/profile/source/evidence implications; and an incremental migration/rollback sequence. Craig approved Option A at G2; the design workstream is complete. No substantive restructuring has occurred.

The approved G2 choice retains all existing paths/IDs initially, uses existing entry/topic/adoption pages for logical views and accepts the single-owner coordination map subject to explicit per-file dispatch. Any later move or concrete normative/applicability change requires its actual separate approval. The [preserved owner direction](../Reviews/dace-assets/g2-owner-approval.txt) records the approval itself.

Native `dace-information-architecture-proposal-v1`, governed here, records source revision, script hash/method, every source/target/owner row, three hypothetical maps, reference-resolution observations and limits. Reproduce without applying changes:

```text
.venv/Scripts/python.exe docs/Reviews/dace-assets/analyze_information_architecture.py --root . --issues docs/Planning/dace-issue-register.json --output NEW_PROPOSAL_JSON
```

Inspect the utility before running it. It reads the existing valid documents and issue record, verifies baseline identities and writes only the specified output. It neither moves files nor executes embedded guide commands. The proposal's current-path assertions are checked again before handoff, alongside the repository's declared checks.

## Related Artifacts

- [DACE-02 issue #4](https://github.com/craigholland/craig_architecture/issues/4)
- [Umbrella #2](https://github.com/craigholland/craig_architecture/issues/2)
- [Complete path/ownership map and comparison evidence](dace-02-path-map.json)
- [Issue register and G1 scope](dace-issue-register.md)
- [Accepted baseline](../Reviews/dace-01-baseline.md)
- [Approved issue structure](dace-execution-plan.md)
