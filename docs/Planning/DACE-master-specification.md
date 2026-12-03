---
id: craig-architecture-dace-master-specification
title: DACE Master Specification
summary: Govern the staged simplification of architecture consumption while preserving meaning, modular adoption and historical evidence.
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
- consumption
- planning
related:
- ../Authoritative/Identity/approval-and-deviation-policy.md
- ../Authoritative/Canon/Ontology/Documentation-Ontology.md
- ../Reviews/post-pass-a-independent-review.md
- ../Reviews/dace-01-baseline.md
- dace-execution-plan.md
- dace-issue-register.md
- dace-02-information-architecture.md
- dace-g2-execution.md
supersedes: []
---

# DACE — Documentation Architecture and Context Efficiency

## Objective

**Specification ID:** DACE-MASTER-001. **Owner:** Craig Holland. **Lead:** Codex. **Candidate implementation engineer:** Dot, subject to approved assignments.

G0 is approved for specification corrections, the read-only inventory and the proposed issue decomposition. Later work remains gated. This planning artifact does not redefine current architectural authority.

Craig subsequently approved the baseline and proposed issue structure on 2026-12-03 and authorized creation of the umbrella/child issues and beginning DACE-02. The [issue register](dace-issue-register.md) records that G1 authorization and actual issue relationships. DACE-02 is design-only; substantive restructuring remains behind G2 and later applicable gates. Other workstreams, corrective implementation and live trials are not dispatched by issue creation.

Craig then explicitly authorized pushing all unpublished work and presenting it in a pull request on 2026-12-03. That authorization covers Git/PR publication of this preparation and design package; it does not approve G2, merge, substantive restructuring, corrective implementation or a collection release. Earlier review and registration records retain their pre-publication subjects.

Craig subsequently merged PR #19 and formally approved **G2 Option A: logical reorganization at existing paths**. The [G2 execution record](dace-g2-execution.md) records the exact approval and current scope: complete DACE-02, execute fresh DACE-11A before intervention, begin continuous DACE-09, permit DACE-07 analysis and prepare material G3 decisions. Existing paths/IDs, core, ontology, policy and historical evidence remain unchanged. Earlier authorization paragraphs describe their original stage; this paragraph and the final execution statement describe current authority.

The original nineteen numbered subjects are retained for traceability; their order now follows the seven ontology planning sections rather than their former top-level numbering.

### 1. Mission

Restructure the Craig Architecture repository to make its architectural knowledge easier to understand, discover, adopt, implement, and maintain.

The repository has grown into a substantial collection of architectural principles, engineering practices, implementation standards, agentic-development guidance, governance decisions, historical research, examples, and supporting tooling.

Although the collection is comprehensive, its current organization creates several risks:

1. Governance and documentation-management material increasingly competes with actual architectural knowledge for prominence.
2. Repeated boilerplate and overlapping explanations consume unnecessary documentation space.
3. The quantity and density of documentation can overwhelm AI coding agents and consume disproportionate context-window capacity.
4. The current presentation can make Craig Architecture appear to be an all-or-nothing methodology rather than a collection of independently useful engineering ideas.
5. Discovering the minimum relevant documentation for a particular engineering task can require more effort than it should.
6. The repository's growing complexity risks undermining one of its fundamental philosophies: building quickly without accumulating unnecessary architectural debt.

DACE addresses these problems through a deliberate restructuring of the repository's information architecture.

The objective is not simply to reduce the number of files or words.

**The objective is to maximize the practical engineering value of Craig Architecture while minimizing the effort and context required to understand and apply it.**
### 2. Governing Philosophy

All DACE work must preserve and reinforce the following philosophy.

#### 2.1 Build dirty in a clean way

This is the central mantra of Craig Architecture.

Software development should be practical, iterative, and fast.

Developers should be able to:

- Start with a small working implementation.
- Experiment without designing an entire system prematurely.
- Introduce abstractions when actual needs justify them.
- Evolve implementations without unnecessary rewrites.
- Deliver useful functionality early.
- Preserve the architectural decisions that make future changes manageable.

Building dirty in a clean way does not mean ignoring architecture until later.

It means avoiding unnecessary complexity while preserving meaningful ownership, boundaries, dependencies, contracts, and behavioral guarantees.

Architecture should facilitate development, not become an obstacle to it.

#### 2.2 Craig Architecture is modular, not all-or-nothing

Craig Architecture must be presented as a collection of good architectural ideas, engineering practices, and development methodologies.

A developer should be able to adopt an individual practice without adopting the entire collection.

Examples:

- A developer may adopt the hierarchical `__ai__.md` local-contract mechanism without adopting Hexagonal Architecture.
- A developer may adopt domain/application/infrastructure separation while preferring a different approach to external capabilities.
- A developer may adopt the Record Identity Standard without adopting the agentic-development methodology.
- A developer may adopt the agentic-development practices without adopting a particular programming language or persistence technology.
- A developer may adopt selected Python implementation conventions without adopting the rest of the architecture.

The collection must explain relationships and dependencies between practices where they genuinely exist.

It must not invent dependencies merely to encourage comprehensive adoption.

**Independent usefulness is a design objective for every practice.**

#### 2.3 Preserve formal core conformance

Modular adoption must coexist with the already-approved formal core.

The existing ten universal obligations and seven conditional concerns remain authoritative.

The distinction is:

- An individual practice can be adopted independently.
- A combination of practices can be adopted as a locally defined engineering approach.
- Formal Craig Architecture core conformance continues to mean satisfying the approved core obligations within the stated scope.

Do not change the approved core merely to accommodate the new documentation organization.

The modular practice catalog must not silently become an alternative core profile.

#### 2.4 Architecture and methodology are complementary

Craig Architecture serves two related purposes:

**Reference architecture:** Explains architectural principles, design concepts, patterns, trade-offs, and engineering practices.

**Engineering methodology:** Explains how to apply those principles throughout software development, from initial design through implementation, testing, review, integration, and evolution.

Both are important.

The architectural philosophy provides the foundation. Engineering practices demonstrate how to apply it.

Neither should become a mandatory all-encompassing framework.

## Inputs

- [Approval and deviation policy](../Authoritative/Identity/approval-and-deviation-policy.md), [core obligations](../Authoritative/Identity/core-profile-obligations.md), and [version policy](../Authoritative/Identity/initial-profile-and-version-policy.md).
- [Ontology](../Authoritative/Canon/Ontology/Documentation-Ontology.md), [authoring binding](../Authoritative/Identity/repository-authoring.md), root/documentation local contracts and actual [tool instructions](../../tools/README.md).
- Baseline remote main: `210a98b3eb50a3675b4005881c3825835dcdc905`, checked on 2026-12-03; the inventory uses immutable Git objects and reports later inputs separately.
- [Durable R01–R06 review](../Reviews/post-pass-a-independent-review.md), unchanged earlier source ledgers/reviews and the [baseline findings](../Reviews/dace-01-baseline.md).
- Craig's explicit approval and seven clarifications on 2026-12-03, incorporated here; the original supplied draft's digest is retained in the new baseline evidence.

## Proposed Work

### 3. Target Documentation Architecture

The repository must be reorganized around four conceptual documentation layers.

These are documentation and discovery layers, not mandatory layers of a software application.

#### Layer 1 — Architecture at a Glance

**Purpose:** Give developers and AI agents a quick understanding of Craig Architecture and how to use it.

This layer should be the primary introduction for new readers.

It should include:

- What Craig Architecture is.
- Its purpose and intended audience.
- The philosophy of building dirty in a clean way.
- The modular adoption philosophy.
- Fundamental architectural terminology.
- A high-level architectural mental model.
- Relationships between architecture, engineering practices, and governance.
- How to discover and adopt individual practices.
- A concise quick-start guide.

The introductory material should not require readers to understand the repository's governance mechanisms, historical evolution, or complete technical canon.

An interested developer should be able to understand the fundamental philosophy in approximately five to ten minutes.

The introduction should make clear that readers can adopt individual ideas without embracing the entire collection.

#### Layer 2 — Architectural Canon

**Purpose:** Provide the actual architectural knowledge and reasoning that define Craig Architecture.

This is the intellectual heart of the repository.

The architectural canon should concentrate on subjects such as:

##### Foundational architecture

- Architectural ownership and responsibility.
- Separation of concerns.
- SOLID principles.
- Clean Architecture.
- Hexagonal Architecture.
- Dependency inversion.
- Component architecture.
- Contracts and boundaries.
- Composition and dependency injection.
- Cohesion and coupling.
- Architectural evolution.

##### Domain modeling

- Domain-driven design concepts.
- Ubiquitous language.
- Bounded contexts.
- Entities and value objects.
- Identity and relationships.
- Roles and participation.
- Aggregates and invariants.
- Domain behavior.
- Domain and application services.
- Commands, events, and work lifecycles.
- Temporal meaning and historical state.

##### Application and system design

- Domain/application/infrastructure responsibilities.
- Component ownership.
- Service boundaries.
- External capability integration.
- Error and failure semantics.
- State ownership.
- Persistence boundaries.
- Transactions and consistency.
- Derived representations.
- Recovery and reconciliation.

##### Design evolution

- Proportionate abstraction.
- Avoiding premature optimization and generalization.
- Refactoring and architectural migration.
- Maintaining contracts.
- Identifying architectural debt.
- Balancing implementation speed with long-term maintainability.

The canon should explain the reasoning behind architectural ideas, their appropriate use, limitations, and interactions.

It must not become a catalog of mandatory patterns.

For example, Hexagonal Architecture should be explained as a useful approach to managing external capabilities, not as a compulsory design for every application.

#### Layer 3 — Engineering Practices and Supplements

**Purpose:** Translate architectural knowledge into practical implementation guidance.

This layer should contain independently adoptable practices, implementation conventions, technology supplements, and development methodologies.

Organize content by meaningful subject and adoption boundary.

Potential categories include:

##### Application engineering

- Python implementation conventions.
- Frontend architecture.
- Domain/application/infrastructure implementation patterns.
- Persistence and ORM practices.
- Database identity conventions.
- Transaction ownership.
- Error handling.
- Testing and verification.

##### AI-assisted engineering

- Hierarchical `__ai__.md` local contracts.
- AI contributor guidance.
- Agent roles and responsibilities.
- Skills and specialist capabilities.
- Delegation and handoffs.
- Agentic workflows.
- Context management.
- Independent review.

##### Delivery and quality

- Task decomposition.
- Branching and integration.
- Pull-request practices.
- CI/CD.
- QA and verification.
- Evidence management.
- Release and repository operations.

##### Technology supplements

- Python.
- SQLAlchemy and Alembic.
- React and TypeScript.
- GitHub.
- Other technologies when justified by actual reusable guidance.

The catalog must distinguish practice nature, adoption relationships and technology scope as independent descriptions. Identify optional implementation techniques and project-specific examples without creating competing normative owners. These conceptual navigation layers are not new ontology classes.

Each practice should have an explicit adoption boundary.

Selecting one practice must not implicitly select unrelated practices.

#### Layer 4 — Governance and Maintenance

**Purpose:** Maintain the integrity, authority, consistency, and evolution of Craig Architecture itself.

This layer retains:

- Architectural authority and approval policies.
- Core profile and obligations.
- Adoption and deviation policies.
- Versioning and compatibility.
- Documentation ontology.
- Source reconciliation.
- Historical research.
- Release management.
- Repository authoring conventions.
- Maintainer tooling.
- Buildout and review records.

Governance is important and must remain rigorous.

Repository-maintenance governance should stay outside ordinary engineering-practice routes. Adopter-facing explanations of core obligations, applicability, conformance, deviations and standards decisions must remain directly accessible when relevant; governance separation must not hide information needed for responsible adoption.

Governance documentation should not dominate the primary reader experience.

Historical research, review evidence, source inventories, and buildout records should remain outside ordinary consumer reading routes.

### 4. Modular Practice Model

Establish a consistent way to present and classify independently adoptable practices.

#### 4.1 Practice documentation

Each substantive practice should answer the following questions:

| Question | Required information |
|---|---|
| What is it? | Concise description and terminology |
| What problem does it solve? | Motivation and engineering problem |
| Why should I use it? | Benefits and trade-offs |
| When should I use it? | Applicability and suitability |
| When should I avoid it? | Costs, limitations, and alternatives |
| How do I implement it? | Practical guidance and examples |
| What does it depend on? | Genuine prerequisites and complementary practices |
| How do I know it works? | Meaningful verification guidance |

The depth of each explanation should be proportionate to the complexity and consequences of the practice.

Not every small convention requires a substantial standalone document.

#### 4.2 Adoption classification

Use three independent dimensions in concise practice descriptions:

| Dimension | Examples | Meaning |
| --- | --- | --- |
| Practice nature | Architectural principle, engineering standard, implementation convention/technique, methodology | What kind of guidance it supplies. |
| Adoption relationship | Independently adoptable, complementary to a named practice, dependent on a specific prerequisite | How it relates to other practices; relationships are named rather than inferred. |
| Technology scope | Language-agnostic, Python, SQLAlchemy, React, GitHub | Where it applies. |

A practice can be independently adoptable, Python-specific and an implementation convention simultaneously. A project binding identifies a concrete local choice; an example illustrates a choice without becoming a second standard. Use prose, tables and existing metadata where sufficient. Do not add ontology classes, mandatory metadata fields, a taxonomy service or a dependency resolver merely to represent these distinctions.

Do not confuse these classifications with formal core-profile obligations.

#### 4.3 Avoid artificial coupling

Document dependencies only where they genuinely exist.

Examples:

- Python-specific conventions require Python.
- SQLAlchemy guidance requires SQLAlchemy.
- A transaction implementation profile requires a defined persistence mechanism.
- A local-contract enforcement tool requires a corresponding contract format.

By contrast:

- `__ai__.md` does not require Hexagonal Architecture.
- UUID record identity does not require DDD.
- Domain/application/infrastructure separation does not require a dependency-injection framework.
- Agentic development does not require a particular agent runtime.

### 5. Documentation Consolidation and Information Density

The current repository contains substantial repeated material.

DACE must reduce unnecessary repetition without sacrificing useful context.

#### 5.1 Establish authoritative ownership

Every substantive architectural concept, normative requirement, and engineering practice must have an identifiable authoritative explanation.

Related documents should reference that explanation rather than independently reproduce it.

A document may summarize an external concept when the summary materially improves comprehension, but it should not create competing normative explanations.

#### 5.2 Reduce boilerplate

Review repeated content including:

- Generic approval and authority disclaimers.
- Repeated statements about non-goals.
- Repeated descriptions of the core profile.
- Repeated technology and framework exclusions.
- Repeated explanations of the documentation ontology.
- Excessive related-artifact lists.
- Repeated definitions and terminology.
- Repeated explanations of adoption and deviation mechanics.

Centralize shared explanations where appropriate.

Use concise references and summaries elsewhere.

Do not mechanically delete repeated language when doing so would make a document ambiguous or unsafe to use independently.

#### 5.3 Preserve necessary local context

Not all repetition is wasteful.

A critical invariant may need to appear in multiple places when an implementer could otherwise overlook it.

A task-specific implementation guide should retain enough context to be usable without requiring an agent to traverse a large dependency chain.

The goal is not zero duplication.

The goal is to avoid redundant documentation while preserving coherent, independently useful guidance.

#### 5.4 Review document boundaries

Determine whether documents should be:

- Retained independently.
- Consolidated with related documents.
- Split into smaller focused subjects.
- Converted into concise navigation pages.
- Reclassified as examples, practices, or governance material.
- Archived as maintainer-only historical evidence.

File count is not an optimization target.

The appropriate unit is a coherent body of knowledge that can be consumed efficiently.

### 6. Context Efficiency and AI Consumption

Context efficiency is an explicit design objective for Craig Architecture.

The repository should be designed for both human readers and AI coding agents.

#### 6.1 Context efficiency principle

Adopt the following principle:

**Documentation should maximize useful engineering knowledge per token consumed.**

An agent should consume the smallest coherent set of documentation necessary to perform its assignment correctly.

#### 6.2 Document summaries

Introduce concise summaries for substantive documentation.

A summary should identify:

- The subject.
- The problem addressed.
- The key architectural decisions.
- Applicability.
- Important prerequisites.
- Links to deeper guidance.

Summaries must not become alternative or conflicting normative sources.

#### 6.3 Progressive disclosure

Organize documentation so readers can obtain additional detail only when needed.

Suggested progression:

1. Quick explanation.
2. Focused implementation guidance.
3. Detailed technical reference.
4. Worked example.
5. Maintainer/research evidence, if relevant.

Not every topic requires all five levels.

#### 6.4 Context budgets

Establish recommended context-consumption targets.

Initial planning targets:

| Reading level | Intended use | Approximate size |
|---|---|---:|
| Quick reference | Understand a practice | 1–3 KB |
| Focused guidance | Make an implementation decision | 3–8 KB |
| Deep reference | Understand complex behavior | 8–15 KB |
| Governance/research | Investigate standards and historical decisions | On demand |

These are design targets, not mandatory document-size limits.

Actual context consumption should be measured in tokens, not inferred solely from file size.

A longer document can be more efficient than several short documents that repeat themselves or require extensive navigation.

#### 6.5 Task-specific reading manifests

Investigate the feasibility of lightweight, task-specific reading manifests.

Examples:

- New application architecture.
- Domain modeling.
- Python implementation.
- Persistence adapter.
- AI contributor setup.
- Agentic development.
- Architecture review.
- Database migration.
- Frontend implementation.

Each manifest should identify:

- Essential reading.
- Conditional reading.
- Optional deeper references.
- Project-local contracts to inspect.
- Applicable engineering practices.
- Genuine prerequisites.

The manifests should be generated or maintained from existing document metadata where practical.

Do not create an elaborate dependency-resolution framework unless actual usage justifies it.

### 7. Navigation and Discovery

Redesign repository navigation around the reader's objective.

The primary question should be:

**What are you trying to accomplish?**

Not:

**Which documentation directory should you browse?**

Task-oriented entry points should cover common activities.

Examples:

| User objective | Suggested route |
|---|---|
| Understand Craig Architecture | Overview and architectural mental model |
| Design a new application | Architecture and domain-modeling guidance |
| Design a component | Ownership, boundaries, and contracts |
| Implement a Python application | Python practices and relevant architecture |
| Introduce AI contributors | Local contracts and agentic practices |
| Design persistence | Storage contracts, identity, and applicable transaction guidance |
| Test an implementation | Testing and verification practices |
| Review architectural changes | Relevant architecture and review guidance |
| Adopt an individual practice | Practice catalog and adoption instructions |
| Formally adopt Craig Architecture | Governance and core-profile guidance |

An agent should not be required to read the entire repository before starting useful work.

### 8. Repository Organization

Design task-oriented access to the four conceptual layers. Prefer preserving existing document paths initially; improve navigation and content boundaries before assuming physical movement is needed.

A possible starting point:

```text
craig_architecture/
│
├── README.md
├── AGENTS.md
├── __ai__.md
│
├── docs/
│   ├── 01-overview/
│   │
│   ├── 02-architecture/
│   │   ├── foundations/
│   │   ├── domain-modeling/
│   │   ├── boundaries/
│   │   ├── behavior-and-state/
│   │   └── evolution/
│   │
│   ├── 03-practices/
│   │   ├── catalog/
│   │   ├── adoption/
│   │   └── individual-practices/
│   │
│   ├── 04-engineering/
│   │   ├── languages/
│   │   ├── persistence/
│   │   ├── agentic-development/
│   │   ├── testing/
│   │   ├── verification/
│   │   └── delivery/
│   │
│   └── 05-governance/
│       ├── core/
│       ├── approval/
│       ├── adoption/
│       ├── ontology/
│       └── maintenance/
│
├── maintainer/
│   ├── research/
│   ├── source-reconciliation/
│   ├── reviews/
│   └── buildout/
│
├── examples/
├── profiles/
├── templates/
└── tools/
```

This is illustrative, not an approved final directory structure.

DACE-02 must compare logical reorganization at existing paths against physical movement. The comparison must cover broken/internal and published references, tooling and export/profile path changes, ontology/class-region implications, downstream consumer compatibility, migration/rollback effort and demonstrated reader benefit. Physical moves require justification and an explicit migration/compatibility decision, not merely a tidier tree.

The illustrative `03-practices` catalog and `04-engineering` content both belong to conceptual Layer 3. If retained in a proposal, distinguish discovery from owned implementation guidance; do not duplicate standards between them.

Codex must investigate the existing ontology and tooling before proposing the final layout.

The existing documentation classes, metadata, templates, catalog, and local-contract conventions must remain coherent.

A reorganization must not require changing the ontology simply to accommodate cosmetic directory numbering.

Preserve existing document IDs by default; any identity change requires an explicit compatibility decision. File movement must not accidentally create duplicate authorities or break existing consumer references.

### 9. Historical Knowledge Preservation

This initiative must preserve all previously established architectural decisions and engineering practices.

The existing repository contains historical source reconciliations from:

- Old Coots.
- Context Atlas.
- Multi-Agent Environment.
- Koios Cold.
- Simba.
- Lighthouse.

These sources represent accumulated engineering knowledge.

They must not be discarded merely because the documentation is being reorganized.

#### 9.1 Outstanding historical findings

The previous independent review identified H01–H14.

Pass A addressed H02–H08.

The following findings remain relevant:

| ID | Historical requirement | DACE treatment |
|---|---|---|
| H01 | Derived-data rebuildability as a preferred architectural default | Preserve and classify appropriately |
| H02 | Semantic native-type ownership | Already addressed; preserve |
| H03 | Domain-owned application exceptions | Already addressed; preserve |
| H04 | Consolidated application capability contracts | Already addressed; preserve |
| H05 | Record Identity Standard | Already addressed; preserve |
| H06 | Python absolute imports and Google-style docstrings | Already addressed; preserve |
| H07 | Transaction ownership and session lifetime | Already addressed; preserve |
| H08 | Runnable Python reference alignment | Already addressed; preserve |
| H09 | Local AI-contract enforcement assets | Recover reusable optional mechanisms |
| H10 | Task-based delivery workflow | Preserve as a selectable methodology |
| H11 | Detailed agent skills, protocols, archetypes, and workflows | Recover useful reusable assets |
| H12 | Governed CI and QA standards | Preserve as selectable verification practices |
| H13 | Generated migration policy | Preserve as an optional/selectable migration standard |
| H14 | Established engineering preferences | Distinguish preferred defaults from universal obligations |

Do not treat the historical review findings as automatic approval to introduce new normative obligations.

Their purpose is to preserve historical meaning and identify reusable engineering knowledge.

#### 9.2 Pass A corrective observations

The post-Pass-A independent review also identified R01–R06:

- R01 — MemoryStore behavioral substitution mismatch.
- R02 — Transaction cleanup failure handling and missing failure-injection coverage.
- R03 — Domain and persistence field-constraint alignment.
- R04 — Invalid persisted status translation.
- R05 — Project-binding template lacks explicit selected-standard prompts.
- R06 — Existing documentation catalog validation defect.

These findings originate in ChatGPT's independent post-Pass-A review on December 3, 2026. Preserve their recovered conversation provenance, locations, rationale, remediation and evidence limits in [the durable review](../Reviews/post-pass-a-independent-review.md). R06 must include its exact reproduction: malformed native template identity reaches `catalog()`, whose `issue(p, ...)` references are outside both names' scope and raise NameError instead of a controlled validation diagnostic.

These should be retained as explicit corrective work items.

Determine whether each belongs in a bounded pre-migration correction issue or can safely be addressed in the relevant implementation workstream.

Do not lose them during repository reorganization.

#### 9.3 Preserve historical traceability

Maintain the existing source ledger and review evidence.

When moving documents:

- Preserve historical source identities.
- Preserve source dispositions and rationale.
- Update destination references deliberately.
- Preserve immutable commit references.
- Preserve prior review artifacts, their original subjects, statements and immutable evidence. Use additive old-path-to-current-path mappings if files eventually move; do not rewrite earlier assessments to appear to evaluate later content.
- Record material changes in normative meaning.
- Maintain clear supersession and ownership relationships.

DACE-09 owns preservation and historical traceability throughout the initiative, beginning with the baseline and checking each proposed increment. It does not become a second implementation owner for the documents it audits. Historical research should remain available to maintainers without becoming mandatory reading for consumers.

### 10. Governance and Approval Boundaries

The existing governance model remains authoritative.

Craig Holland retains final architectural authority.

Codex and Dot may perform work within their explicitly assigned engineering responsibilities.

DACE must not silently:

- Change the ten universal obligations.
- Change the seven conditional concerns.
- Alter the approved core profile.
- Change the approval/deviation policy.
- Assign or publish a collection release version.
- Promote unapproved proposals into authoritative requirements.
- Claim formal conformance based on a documentation restructuring.

The existing approval policy determines which changes require Craig's explicit approval.

Editorial consolidation that preserves meaning may proceed under existing authorization.

Changes affecting architectural meaning, applicability, or normative strength must be surfaced for appropriate review and approval.

Preserve the distinction between:

- Technical findings.
- Proposed architectural changes.
- Approved architectural decisions.
- Implementation changes.
- Merge authorization.
- Release and publication authorization.

### 12. Measurement and Baseline

DACE must be evidence-driven.

Codex should establish a baseline before proposing substantive consolidation.

Measure at least:

#### Repository inventory

- Number of tracked files.
- Number of Markdown documents.
- Total words and estimated tokens.
- Distribution by documentation class.
- Distribution by conceptual layer.
- Average and median document size.
- Largest documents.
- Number of examples and templates.
- Number of governance/research artifacts.

#### Content duplication

- Exact repeated paragraphs.
- Repeated boilerplate sections.
- Semantically overlapping explanations.
- Competing definitions of the same concept.
- Repeated normative statements.
- Navigation and cross-reference overhead.

Distinguish exact duplication from useful contextual repetition.

Do not use text similarity alone to determine that content is redundant.

#### Task-specific context consumption

Calculate representative reading sets for:

1. Understanding the architectural philosophy.
2. Designing a new application.
3. Implementing a Python domain feature.
4. Implementing a persistence adapter.
5. Establishing AI contributor guidance.
6. Performing an architecture review.
7. Designing a database migration.
8. Implementing an agentic workflow.

Record:

- Documents selected.
- Total words.
- Estimated tokens.
- Mandatory versus conditional reading.
- Repeated content.
- Missing dependencies.
- Whether the reading set provides enough information to complete the task correctly.

The same counting methodology must be used when measuring the final result.

#### Architectural versus governance balance

Measure the distribution of substantive content across:

- Architectural knowledge.
- Engineering practices.
- Governance.
- Historical research.
- Supporting examples and tools.

Do not simply compare document counts. A single large architectural reference can contain more useful architectural knowledge than twenty short governance records.

Provide both quantitative results and qualitative observations.

#### Reproducible counts and comparable trials

Pin the exact source commit, input file inventory/hashes, counting script/version, tokenizer package/version and encoding before comparison. DACE-01 uses UTF-8 Git-blob text and reports word counts, literal documentation tokens including metadata/fences, and body-only counts separately. Keep raw-byte identity distinct from newline-normalized reading text. Label tokenizer counts as estimates of model context, not actual API-billed or runtime-reported usage. Record model-reported usage separately where available; do not infer it from bytes.

Count the full task reading set: navigation, required explanation, conditional prerequisites actually triggered, examples, applicable local contracts and repeated reads. Report unique-file costs and observed cumulative reading cost separately; static reading-set estimates do not establish what a fresh agent actually read. Record selection rationale, omitted/conditional material and coverage limitations.

Before any DACE content/navigation intervention, freeze baseline trial tasks, model/provider/version where controllable, instructions, clean context/memory restrictions, tool access, local project fixtures, time/context limits and scoring rubric. Use matched baseline/final conditions and record drift; do not compare a new model with an older model and attribute the difference to documentation. Preserve prompts, outputs, read traces, file changes, checks, errors/escalations and limitations. Avoid reusing the same agent context or exposing expected answers.

Score successful task completion, architectural correctness, required invariant preservation, failure-case recognition, respect for local contracts and unnecessary abstraction alongside tokens, repeated reads, navigation steps and elapsed time. Lower token consumption alone is not success. A quality regression cannot be hidden by an aggregate efficiency score. DACE-01 static measurements and existing WP13 trials are not new matched DACE behavioral trial results. The G0 deliverable proposes the fresh-trial protocol; execution/assignments follow explicit workstream authorization.

Present baseline findings at G1 and agree concrete quality floors and efficiency targets before intervention. Retain all material technical requirements and local caveats needed for correct independent application; do not optimize an artificial file-size or token quota.

## Sequencing

### 11. Migration Strategy

DACE must proceed incrementally.

A successful inventory and architectural design must precede substantive repository restructuring.

Avoid large, simultaneous changes that make it difficult to establish whether architectural meaning has been preserved.

Each migration task must identify:

- Existing source documents.
- Target documents or locations.
- Content being preserved.
- Content being consolidated.
- Content being split.
- Content being reclassified.
- Existing references requiring updates.
- Verification requirements.
- Rollback or recovery considerations.

Use coherent PRs.

Avoid a single enormous PR containing unrelated architectural changes, documentation moves, governance changes, and tooling rewrites.

Where practical, preserve stable file identity and use Git-aware moves.

After each meaningful migration:

1. Verify local document contracts.
2. Verify metadata and navigation.
3. Verify links and catalog generation.
4. Check source and destination content.
5. Review normative meaning.
6. Update relevant project contracts.
7. Record actual verification results.

Do not delete historical material merely because it is no longer part of the primary consumer route.

### 13. Agentic Development and Work Distribution

The initiative should support parallel execution by Codex and Dot.

#### 13.1 Codex — Lead Engineer

Codex owns:

- Master-specification interpretation.
- Repository inventory and architecture proposals.
- Issue decomposition.
- Dependency management.
- Architectural consistency across workstreams.
- Review of implementation PRs.
- Integration planning.
- Verification and readiness reporting.
- Escalation of genuine architectural decisions.

Codex should not assume that it can approve new architectural meaning merely because it authored the proposed documentation.

#### 13.2 Dot — Implementation Engineer

Dot should receive bounded implementation assignments.

Potential responsibilities include:

- Repository inventory scripts.
- Document-size and token analysis.
- Duplication analysis.
- Documentation consolidation.
- File migration.
- Link and catalog reconciliation.
- Practice-catalog implementation.
- Task-manifest tooling.
- Example restructuring.
- Verification automation.

Dot should return coherent PRs with precise verification evidence and identified limitations.

#### 13.3 Parallel work

Codex should identify opportunities to parallelize independent work.

However:

- Do not assign multiple workers conflicting ownership of the same authoritative documents.
- Establish a shared migration map.
- Establish clear source/target ownership.
- Coordinate dependent PRs.
- Avoid having one worker restructure documents while another is still measuring or authoring their source content.
- Integrate through coherent, reviewable increments.

#### 13.4 Issue structure

Codex should create a parent Epic/umbrella issue and bounded child issues.

Every child issue must include:

- DACE master-specification reference.
- Objective.
- Scope.
- Explicit non-goals.
- Source documents and expected destinations.
- Dependencies.
- Assigned engineering responsibility.
- Acceptance criteria.
- Verification requirements.
- Relevant approval boundaries.
- Expected PR deliverable.

Child issues must be independently understandable without reproducing the entire master specification.

The master specification remains the common source of truth.

---

#### Exclusive implementation ownership

Maintain one assigned implementation owner per authoritative document at a time in the approved issue/migration map. DACE-04 owns architectural canon content, DACE-05 engineering-practice content, DACE-06 governance organization, and DACE-10 approved integrated migration/navigation mechanics. DACE-07 owns consolidation analysis, candidate recommendations, context-counting and conventions; content owners apply its approved recommendations. DACE-09 audits preservation throughout without parallel edits to owned content. Codex coordinates transfers before dependent PRs. Dot receives no execution assignment merely because a proposed issue names it as a candidate engineer.

### 14. Workstream Decomposition

The following workstreams define the intended scope. Codex should refine the decomposition and may introduce additional child issues when justified.

#### DACE-01 — Repository Inventory and Quantitative Baseline

**Priority:** First  
**Execution:** Read-only

Inventory the current repository and produce the baseline described in Section 12.

Identify:

- Existing documentation distribution.
- Architectural versus governance weighting.
- Repeated content.
- Candidate document consolidations.
- Navigation complexity.
- Task-specific context costs.
- Historical coverage and outstanding findings.

Produce a factual report with exact repository revision and reproducible measurement methodology.

**Strict restriction:** No existing files may be moved, deleted, consolidated, rewritten, or reclassified during this workstream.

Deliver the report for Craig's review.

#### DACE-02 — Target Information Architecture

Design the final four-layer documentation organization.

Produce:

- Target directory structure.
- Existing-to-target document mapping.
- Content ownership model.
- Navigation strategy.
- Practice classification.
- Historical material treatment.
- Local-contract and ontology implications.
- Migration dependencies.

Compare logical reorganization against physical movement using the explicit compatibility, ontology, tooling, reference and benefit criteria in Section 8. Preserve current paths initially; any proposed move needs a concrete migration/compatibility decision.

Do not implement the migration yet.

Present the proposed target structure and migration strategy for Craig's approval.

#### DACE-03 — Architecture at a Glance

Create the new Layer 1 experience.

It should communicate the philosophy, mental model, modular adoption, and task discovery approach.

Keep it concise, accessible, and practical.

A reader should be able to understand what Craig Architecture offers without reading the full canon.

#### DACE-04 — Architectural Canon Consolidation

Reorganize Layer 2.

Review existing architecture and domain-modeling content.

Identify opportunities to:

- Consolidate overlapping material.
- Clarify ownership of architectural concepts.
- Improve technical explanations.
- Add missing practical examples.
- Separate core principles from optional patterns.
- Improve connections between related concepts.

Preserve technical depth where justified.

Avoid turning the canon into a prescriptive application framework.

#### DACE-05 — Modular Engineering-Practice Library

Design and implement Layer 3's practice catalog and documentation model.

Recover and organize historical practices, including H09–H14 where applicable.

Establish clear adoption classifications, prerequisites, relationships, and implementation guidance.

Preserve the distinction between optional practice adoption and formal core conformance.

#### DACE-06 — Governance Separation

Reorganize Layer 4.

Preserve existing authority, approval, adoption, versioning, ontology, historical evidence, and maintenance requirements.

Reduce unnecessary governance material in ordinary consumer reading routes.

Do not weaken governance itself.

#### DACE-07 — Documentation Consolidation and Context Optimization

Analyze repeated content across all four layers and propose consolidation conventions. DACE-07 does not own a competing wholesale editing pass; the assigned content owners apply approved changes.

Establish:

- Authoritative concept ownership.
- Concise summaries.
- Progressive disclosure.
- Cross-reference conventions.
- Recommended context budgets.
- Context measurement methodology.

Prioritize meaningful reduction in agent reading costs.

#### DACE-08 — Navigation and Task Manifests

Create concise human and agent entry points.

Implement task-specific reading routes and investigate machine-readable manifests.

A manifest should be useful without requiring a complex resolver or mandatory additional tooling.

#### DACE-09 — Historical Knowledge Reconciliation

Operate throughout DACE: establish the original evidence/path/requirement inventory at DACE-01, review proposed mappings at DACE-02, and verify preservation in every content/migration increment.

Explicitly reconcile H01–H14.

Preserve source identities and historical review evidence.

Distinguish:

- Preserved requirements.
- Refined requirements.
- Optional practices.
- Preferred defaults.
- Project-specific choices.
- Superseded guidance.
- Unresolved decisions.

#### DACE-10 — Repository Migration and Integration

Perform the approved physical/logical restructuring.

Coordinate document moves, consolidations, links, metadata, catalogs, local contracts, templates, examples, and supporting tooling.

Use bounded PRs and an explicit migration sequence.

#### DACE-11 — Independent Agent Usability Trials

Use matched fresh-agent baseline and final trials. Freeze the protocol and capture the baseline before documentation intervention; run final trials after integration using comparable conditions. G0 plans these trials without claiming they have run.

Select representative engineering tasks covering:

- Architecture comprehension.
- Domain modeling.
- Python implementation.
- Persistence.
- AI contributor setup.
- Architecture review.
- Agentic development.

Measure successful completion, architectural correctness and invariant preservation alongside reading volume, cumulative/repeated context cost, navigation effort and unnecessary abstraction. Apply the reproducibility and comparison rules in Section 12.

Evaluate whether agents can independently locate and apply the correct practices without unnecessary escalation or overengineering.

Preserve the actual trial inputs, outputs, relevant file changes, checks, and limitations.

#### DACE-12 — Final Assessment and Readiness

Produce an integrated assessment covering:

- Architectural knowledge preservation.
- Modular adoption.
- Governance integrity.
- Documentation efficiency.
- Navigation effectiveness.
- Agent comprehension.
- Implementation quality.
- Historical coverage.
- Outstanding limitations.

Compare results against the DACE-01 baseline.

Present the final result to Craig for acceptance.

Codex must not assign a collection version, tag, publish a release, or deploy anything without separate authorization.

---

#### Bounded corrective prerequisites

Propose DACE-C01 (R01–R04 fixture behavior/failure contracts), DACE-C02 (R06 validation failure), and DACE-C03 (R05 selected-standard prompts) as separate bounded issues. No corrective implementation is authorized by G0. R06 must be resolved before dependent migration-validation claims; relevant fixture corrections precede reuse of that fixture as a trustworthy implementation example. R05 precedes acceptance of the modular-adoption binding experience. Reproduce each finding first and preserve the historical observation even when corrected. Record any approved deferral with its dependent work and consequence.

### 17. Execution Gates and Owner Decisions

The work must be divided into explicit gates.

| Gate | Deliverable | Craig's involvement |
|---|---|---|
| G0 | Specification corrections, read-only DACE-01 inventory and proposed issue decomposition | Approved by Craig on 2026-12-03 for this bounded scope only; no substantive restructuring |
| G1 | Inventory and issue structure accepted on 2026-12-03 | Create the approved backlog and begin DACE-02 design only; G2 restructuring remains unapproved |
| G2 | Approved Option A on 2026-12-03 | Four logical layers at existing paths/IDs; baseline trials, continuous preservation and bounded consolidation analysis released; physical movement not approved |
| G3 | Layer and practice design | Review material normative decisions |
| G4 | Initial restructuring increments | Review coherent PRs and consequential changes |
| G5 | Integrated documentation migration | Review integration and preservation |
| G6 | Agent usability trials | Review findings and remaining gaps |
| G7 | Final readiness assessment | Accept the completed work |

Codex should distinguish decisions that genuinely require Craig from ordinary engineering decisions within an approved task.

Do not repeatedly interrupt Craig for routine implementation details.

Continue independent, authorized work while waiting for decisions that affect dependent work.

Where a question cannot be resolved without changing architectural meaning, produce a concise decision request identifying:

- The question.
- Why it matters.
- Alternatives.
- Recommendation.
- Consequences.
- Affected work.
- Whether unrelated work can continue.

---

G0 approval does not approve the eventual target structure, normative prescriptions, correction implementation, live agent assignments, issue-backlog creation, merge, collection-version assignment or publication. Present G1 baseline findings and the proposed issue/dependency/ownership structure before creating the full backlog. The user's current authorization covers editing this specification, producing the execution proposal and adding properly classified review/evidence outputs; the inventory itself reads the pinned source revision without modifying its files.

### 18. Immediate Instructions to Codex

Following Craig's G0 and limited G1 authorizations on 2026-12-03:

#### Step 1 — Establish the baseline

Inspect the current remote `main` branch and all applicable repository contracts.

Record the exact commit.

Do not rely on a previously observed revision without checking the current repository.

#### Step 2 — Analyze the specification

Identify any ambiguities, dependencies, sequencing concerns, or conflicts with existing approved decisions.

Do not resolve conflicts by silently changing the specification or the core.

#### Step 3 — Decompose the initiative

Create a proposed parent Epic/umbrella issue and a set of child issues covering DACE-01 through DACE-12.

Refine the workstreams as necessary.

Identify dependencies, parallel opportunities, and distinct ownership boundaries for Codex and Dot.

#### Step 4 — Present the issue plan

Before creating a large number of GitHub issues, provide Craig with the proposed decomposition, dependencies, assignments, and gates.

The initial issue proposal should be concise enough to review but sufficiently detailed to evaluate completeness.

After Craig approves the decomposition, create the parent and child issues.

#### Step 5 — Begin DACE-01

G0 approval authorizes the strictly read-only DACE-01 inventory and preparation of the proposed issue decomposition. It does not authorize substantive restructuring or corrective implementation. Subsequent work follows its defined gates.

G1 approval now accepts that baseline/decomposition and authorizes issue creation and DACE-02 design. Produce the information-architecture comparison for G2 review; do not implement its proposed organization.

Do not begin DACE-02 implementation or substantive repository restructuring until the inventory is complete and its findings have been presented.

#### Step 6 — Maintain traceability

All child issues and resulting PRs must reference:

- The parent DACE issue.
- This master specification.
- Their relevant workstream and acceptance criteria.

Codex maintains overall progress and integration awareness.

#### Step 7 — Coordinate Dot

After the issue decomposition and relevant execution scope are approved, delegate bounded, independently executable work to Dot. G0 proposes ownership and assignments; it does not dispatch implementation work.

Do not give Dot broad authority to reinterpret architectural philosophy or make unapproved normative changes.

Codex remains responsible for integration and architectural consistency.

---

## Risks And Unknowns

The size and duplication problems are hypotheses to measure, not permission to remove technical depth. Four conceptual layers, three descriptive practice dimensions and five ontology classes solve different problems; keep them separate. Existing published paths, profile pointers and export/checker bindings impose compatibility costs. Runtime/model drift and static reading estimates limit trial comparisons. Earlier source dispositions do not automatically activate new optional standards.

The recovered ChatGPT recap and fresh local reproductions have different provenance. Preserve both; do not manufacture original review severity, exact execution logs or independent validation for work not observed. Concrete unresolved DACE-02/G3 choices remain proposed with affected work identified.

### 16. Explicit Non-Goals

DACE must not:

1. Rewrite Craig Architecture from scratch.
2. Replace the approved core profile.
3. Make every engineering practice mandatory.
4. Eliminate useful technical detail to meet arbitrary word counts.
5. Replace architecture with checklists or generic design-pattern catalogs.
6. Create unnecessary governance machinery.
7. Create an elaborate documentation-generation framework without a demonstrated need.
8. Delete historical knowledge simply because it is not part of ordinary reader navigation.
9. Introduce a universal software application directory structure.
10. Mandate a programming language, framework, database, ORM, or AI provider.
11. Introduce unnecessary document classes or metadata axes.
12. Treat a successful documentation check as proof of architectural correctness.
13. Treat agent trial success as proof of production readiness.
14. Publish a release without separate authorization.

---

## Exit Criteria

### 15. Quality and Acceptance Criteria

DACE is not complete merely because the repository has been reorganized or its file count reduced.

The following outcomes are required.

#### 15.1 Architectural quality

- The architectural philosophy is immediately discoverable.
- The four documentation layers are clear.
- Architectural knowledge is the primary consumer experience.
- Governance remains rigorous but does not dominate ordinary reading.
- The canon explains principles and trade-offs rather than mandating unnecessary patterns.
- Engineering practices are independently adoptable where appropriate.

#### 15.2 Historical preservation

- H01–H14 have explicit dispositions.
- Pass A decisions remain intact.
- R01–R06 have explicit dispositions and corrective outcomes.
- No previously approved requirement has been silently weakened.
- Historical source identities and evidence remain traceable.
- Supersession is explicit where guidance genuinely changes.

#### 15.3 Documentation efficiency

- Repeated boilerplate is materially reduced.
- Normative concepts have clear authoritative owners.
- Common task reading sets are measurably more efficient.
- Summaries accurately represent detailed guidance.
- Navigation is straightforward.
- No artificial size quotas have damaged technical completeness.

#### 15.4 Modular adoption

- Individual practices can be discovered and adopted independently.
- Genuine prerequisites are documented.
- Complementary practices are identified.
- Optional implementation techniques remain optional.
- Formal core conformance remains distinct from selective practice adoption.

#### 15.5 Agent usability

- Agents can identify relevant documentation from task-oriented entry points.
- They do not need to read unrelated governance or historical research.
- They can apply selected practices without needing the entire collection.
- They preserve important architectural invariants.
- They avoid unnecessary abstraction and ceremony.
- Independent trials demonstrate meaningful improvements over the baseline.

#### 15.6 Repository integrity

- Documentation ontology remains valid.
- Metadata and document identities remain consistent.
- All required links resolve.
- Catalogs are current.
- Local contracts accurately describe their scopes.
- Supporting tools remain functional.
- Examples agree with their authoritative guidance.
- All relevant verification commands have actual recorded outcomes.

---
### 19. Final Guiding Principle

The success of DACE should be judged by the experience of someone encountering Craig Architecture for the first time.

Can they find a useful idea?

Can they understand why it exists?

Can they decide whether it applies to their situation?

Can they implement it without adopting an unnecessarily large methodology?

Can they move quickly without sacrificing the ability to evolve their software cleanly?

Can an AI agent do all of this without consuming an unreasonable amount of its context window?

If the answer to these questions is yes, DACE has succeeded.

Craig Architecture should be a toolbox, not a tollbooth.

It should make good engineering easier, not make developers work harder to satisfy an architectural methodology.

**Build dirty in a clean way.**

That philosophy applies not only to the software we build, but also to the architecture and documentation we create to help others build software.

**Original G2 execution checkpoint (2026-12-03):** G0/G1 preparation is complete. Craig approved G2 Option A on 2026-12-03 and authorized DACE-11A baseline execution before intervention, continuous DACE-09, bounded DACE-07 analysis and preparation of material G3 decisions. DACE-02 is complete. Git/PR publication remains authorized; PR #19 was merged by Craig. Substantive content/corrective implementation follows its remaining prerequisites and approvals. No physical movement, changed core/ontology/normative applicability, later merge, collection version, release or deployment is authorized by G2. See the [execution record](dace-g2-execution.md).

**Current status (2026-12-03):** G2's existing-path design is implemented in #26-30; separately approved A/H01 and B/H13 are implemented in #27/#28. #31 froze the verified guide at `f4a75ba29d4c95b732707593c40e323d1f3237c4`; #33 preservation and #32 final evidence do not change the frozen subject. The [integrated assessment](../Reviews/dace-12-integrated-assessment.md) records the achieved scope, 8/8 architectural passes and the protocol limits and unproven reading target. Craig [accepted G7](../Reviews/dace-g7-acceptance.md) with those limits. Codex's temporary DACE-only delegation covers independent review, any bounded revisions and the passing exact-head merge of the final recording PR; it ends when that merge and closure of #18 and #2 are complete. It transfers no reserved decisions or future authority. See the [current execution record](dace-g2-execution.md) and [accepted comparison](dace-comparison-addendum.md). No collection version, release or physical move is authorized.

## Related Artifacts

- [Proposed execution and issues](dace-execution-plan.md)
- [DACE-01 baseline](../Reviews/dace-01-baseline.md)
- [Post-Pass-A independent review preservation](../Reviews/post-pass-a-independent-review.md)
- [Approval policy](../Authoritative/Identity/approval-and-deviation-policy.md)
- [Ontology](../Authoritative/Canon/Ontology/Documentation-Ontology.md)
