---
id: craig-architecture-research-findings
title: "Craig Architecture: research findings and open questions"
summary: "Investigates established architectural concepts, interpretations, and unresolved questions for Craig review."
doc_class: exploratory
template_refs:
  metadata: base_metadata@1.0.0
  content: general_content@1.0.0
status: active
created: 2026-12-02
last_reviewed: 2026-12-02
owners: [craig-holland]
tags: [architecture, research, open-questions, domain-modeling]
related:
  - "./craig-architecture-historical-evolution.md"
  - "./source-inventory.md"
  - "./simba-architecture-study.md"
  - "../../README.md"
supersedes: []
---

# Craig Architecture: research findings and open questions

## Context

Status: exploratory research for Craig's review, 2026-12-02. This document does not adopt or amend architectural canon. Craig Holland retains final architectural authority.

Read with the [historical study](craig-architecture-historical-evolution.md) and [source inventory](source-inventory.md). “Historical evidence” below means statements in the inspected snapshots. “Interpretation” means this study's reading of that evidence. “Future question” means an unresolved choice, not an approved direction. Craig's assignment supplies the present emphasis on Hexagonal Architecture and interest in DDD; that instruction is distinguished from older adoption evidence.

## Content

### 1. Established historical principles

| Principle | Historical evidence and qualification |
| --- | --- |
| Preserve stable core meaning as mechanisms change | MAE's central philosophy, retained and elaborated in Context Atlas, Old Coots, and Koios. [MAE core][m]; [Context Atlas core][a]; [Koios core][k]. |
| Separate translating, coordinating, deciding, contracting, and implementing | The later responsibility model makes these explicit. Domain reasoning is distinct from use-case orchestration, delivery handling, and external integration. [Context Atlas responsibilities][a-layers]. |
| Protect inward source dependency | Unconditional from Context Atlas onward. MAE's explicit early adapter-instantiation allowance is historical evidence of a weaker earlier formulation. It is not a current exception inferred for future work. [MAE allowance][m-port]; [later invariant][a-invariant]. |
| Develop toward maturity without premature machinery | Present throughout; later Explore/Exploit judgment distinguishes temporary placement from migration-resistant coupling. No mandatory DI container, exhaustive port catalog, or empty package tree follows. [Context Atlas maturity][a-invariant]. |
| Distinguish canonical truth from derived representations | Caches, indexes, summaries, embeddings, views, and serialized/provider shapes must not quietly compete with their source of meaning. Rebuildability wording varies; see tension T5. [MAE principles][m-principles]; [Koios state][k-state]. |
| Prefer explicit, reproducible behavior | State transitions, inputs, and invariants should be understandable. Koios elaborates time, randomness, observations, units, ordering, rounding, and failure behavior. [MAE principles][m-principles]; [Koios determinism][k-determinism]. |
| Keep change understandable and reviewable | Semantic increments, code cohesion, ownership, and selective public contracts matter as much as line counts. [Planning][a-plan]. |
| Make architectural intent usable by humans and AI | Nearby contracts, read order, verification, and drift signals are part of the architecture's working practice. Stale guidance and passing automation have explicit trust limits. [AI guidance][a-ai]; [Old Coots contract reconciliation][o-ai]. |
| Preserve distinctions in authority and scope | Language supplements, project bindings, local contracts, plans, reviews, and neighboring canon do different jobs. Neither recency nor successful tools silently creates adoption. [Canon boundaries][a-canon]; [ontology][ontology]. |

Interpretation: the architecture's distinctive contribution includes how a system and its collaborators move toward maintainability. Clean Architecture, SOLID, Hexagonal Architecture, and DDD do not exhaust that philosophy.

### 2. Established implementation guidance

These are established in the historical documents within their stated scope, not automatically installed requirements of this new research repository.

- **Boundary translation:** map transport DTOs, ORM rows, and provider payloads at their boundaries; express inner contracts with the consumer's vocabulary. Keep core invariants independent of frameworks and persistence. [Core boundary guidance][a-boundary].
- **Explicit composition:** use constructor/function injection or small factories at outer entry points. Introduce more formal composition when repetition, lifetimes, or environmental variation justify it. Keep service locator/container APIs out of inner layers. [Composition][a-di].
- **Python:** prefer standard-library domain types and narrow structural Protocols; use ABCs for justified shared behavior or nominal semantics. Prefer installable packages, explicit dependencies, curated exports, import safety, and separate architectural test scopes. The `src` layout and Ruff/mypy/pytest baseline are language/tooling guidance. [Python supplement][a-python].
- **Local contracts:** record actual responsibilities, allowed dependencies, exports, file roles, cross-folder assumptions, current limitations, and executable checks. Old Coots adds explicit section reconciliation rather than appended task history. Verification metadata is not human approval. [Template][a-template]; [Old Coots Rule 0][o-ai].
- **Persistence:** the ORM/generated-migration supplement calls for import-safe metadata, an explicit model registry, approved autogeneration, and substantive migration review. Its scope is conditional; it does not make an ORM base class the universal domain model. [Persistence][o-persistence].
- **Verification:** whole-task evidence covers the assembled change, not just its last slice. CI records selected checks, exact commits, results, omissions, and artifact digests; independent review and progression authority remain distinct. [Old Coots planning][o-plan]; [CI evidence][ci].

Interpretation: enforcement examples help expose specific classes of drift. A static import check cannot prove vocabulary ownership, correct invariants, useful decomposition, or genuine runtime substitution. The historical [example-tooling README][examples] makes that trust limit explicit.

### 3. Important architectural disciplines

| Discipline | Complementary responsibility | Relationship to the evidence |
| --- | --- | --- |
| Clean Architecture | Responsibility boundaries, inward source dependencies, and independence from UI, persistence, frameworks, and delivery mechanisms. | Explicit historical foundation, with stronger invariant wording in Context Atlas. |
| SOLID | Responsibility cohesion, extension without broad rewrites, behavioral substitution, focused interfaces, and dependency inversion. | Explicit historical inspiration; practical contract/wiring guidance gives it operational meaning. |
| Hexagonal Architecture | Application capabilities and interactions expressed through ports, with technology translation in adapters. | Explicit inspiration from MAE; consumer ownership and composition become central detailed guidance later. |
| DDD | Domain understanding, language/model boundaries, and appropriate modeling/consistency patterns. | Compatible concepts and a later explicit mention exist. A developed foundational DDD standard is not established by the inspected sources. |
| Evolutionary design and code shape | Choose structure according to maturity while preserving a route to cleanup; keep ownership discoverable. | Integral to Craig Architecture, not merely a side effect of choosing the four named traditions. |
| AgenticDevelopment | Accountable actors, skills, modes, protocols/workflows, bounded delegation, materialization, validation, and drift. | Neighboring canon with its own boundary and downstream bindings. |
| RepoManagement, CI, and documentation ontology | Govern operations/targets, evidence provenance, and document trust/safe use respectively. | Supporting disciplines with distinct ownership; none is automatically subordinate to the main architecture document. |

For external terminology, Robert Martin's [Clean Architecture explanation](https://blog.cleancoder.com/uncle-bob/2012/08/13/the-clean-architecture.html) distinguishes inward source dependencies from runtime control flow. His [SOLID discussion](https://blog.cleancoder.com/uncle-bob/2020/10/18/Solid-Relevance.html) addresses cohesion, extension, substitution, focused interfaces, and dependence on abstractions. These clarify the traditions; they do not override Craig's documents.

Applied to the historical guidance, SRP supports distinct orchestration and domain policy; OCP supports replacement through stable capability contracts; LSP requires adapters/fakes to preserve promised behavior; ISP favors small consumer-shaped ports; DIP keeps implementations dependent on inner contracts. This mapping is interpretation, not a newly adopted five-rule conformance test. A Protocol's matching method signatures alone do not prove semantic substitutability.

### 4. Hexagonal Architecture and Ports/Protocols findings

#### Four different concepts

| Concept | Meaning in this study | Historical grounding |
| --- | --- | --- |
| Port | An application/domain capability or interaction contract owned inward, expressed for its consumer. | [Core port ownership][a-boundary]; [ports responsibilities][a-layers]. |
| Python Protocol | A language-level structural type that can express a narrow port. A Protocol is not intrinsically an architectural port. | [Python Protocol guidance][a-python]. |
| Adapter | An outer implementation/translation that satisfies a port while containing technology-specific shapes and failures. | [Core responsibilities][a-layers]. |
| Dependency injection | Supplying the chosen capability implementation explicitly; selection and graph assembly happen at an outer composition boundary. | [Composition][a-di]. |

Python's official [Protocol specification](https://typing.python.org/en/latest/spec/protocol.html) confirms structural conformance without required inheritance. That mechanism supplies typing, not consumer ownership, business meaning, or runtime wiring. ABCs can be appropriate when nominal identity or shared behavior has concrete value. Static typing is the default; runtime protocol checks are optional language mechanisms.

#### Source direction and runtime behavior

This illustrative source-dependency diagram uses one application-owned port. It is an explanatory interpretation of the prose, not a replacement historical diagram or prescribed package tree.

```mermaid
flowchart LR
    Delivery[Delivery adapter] --> Application[Application service]
    Application --> Domain[Domain rules]
    Application --> Port[Consumer-owned port]
    Adapter[Infrastructure adapter] --> Port
    Composition[Outer composition] --> Application
    Composition --> Adapter
```

At runtime, the application can call the implementation supplied through its port. Its source does not need to import the concrete adapter. Domain and application code remain understandable without provider SDKs or container lookup. Tests can supply a fake through the same contract.

The adapter-to-port arrow expresses contract conformance. With Python structural typing, the adapter need not literally import or inherit the Protocol; the consuming code still depends on the declared capability contract.

Alistair Cockburn's [original Hexagonal Architecture article](https://alistair.cockburn.us/hexagonal-architecture) includes both driving interactions and external capabilities: adapters allow different devices, programs, tests, or databases to interact with the application. The historical Craig documents provide their most detailed port guidance for capabilities required by the inner consumer. A future taxonomy should clarify whether inbound use-case interfaces also receive the formal name “port”; the study does not impose that terminology.

#### Contract quality matters more than interface quantity

The historical guidance supports repositories, gateways, notifications/publication, storage, model-provider capabilities, and useful time/identity seams. Craig's assignment adds examples such as credentials and external integration, without requiring a port for every capability. Extracting an abstraction still needs a meaningful consumer and a clear boundary.

An illustrative consumer asks to store an artifact or obtain a time input in application terms. A contract that merely exposes a vendor request object, database session, or SDK error class preserves the provider's vocabulary instead. Adapters should translate those details. Ports should also make meaningful failure and state semantics clear; otherwise apparently interchangeable implementations can violate invariants despite identical signatures.

Not every dependency of the domain must be an external port. A value object, pure domain policy, or ordinary internal function can stay a direct inner dependency. Not every adapter is an Anti-Corruption Layer in the DDD sense, and not every repository contract is an aggregate repository.

### 5. DDD-aligned historical concepts

The following are historical evidence, with alignment classified rather than overstated:

| Concept | Evidence | Adoption limit |
| --- | --- | --- |
| Domain independence and ownership | Stable reasoning and invariants live inward; persistence and provider shapes are translated. | Compatible with DDD; also explained by Clean/Hexagonal architecture without DDD adoption. |
| Entities and value objects | Named in Context Atlas/Old Coots domain responsibilities and Koios's table. | Their presence does not establish an identity/equality/lifecycle standard. |
| Domain services/policies | Pure domain services, rules, and state transitions are permitted domain responsibilities. | No universal class hierarchy or mandatory object-per-rule pattern follows. |
| Application services | Use-case orchestration, transaction coordination, retries, and external capabilities are distinguished from stable policy. | No aggregate-level transaction rule is specified by that distinction alone. |
| Repositories | Inward-owned repository contracts and outward persistence implementations are explicit. | Aggregate roots, repository-per-aggregate rules, and collection semantics are not formally developed. |
| Domain vocabulary | Consumer-owned contracts and system-owned concepts resist vendor-shaped models. | Alignment with Ubiquitous Language; no developed expert-collaboration or context-language method is established. |
| Events and explicit transitions | Event-oriented design is an early inspiration; Koios's project binding names commands, queries, and events. | This does not establish domain-event semantics, integration delivery, CQRS, or event sourcing. |

The core summary at [Context Atlas lines 846–873][a-ddd] and the identical Old Coots file explicitly mention DDD as a tradition Craig Architecture does not replace. The inspected MAE and Koios architecture sets do not contain a named DDD adoption statement. A targeted search also finds “bounded context” in the skill-attachment model, where it describes attachment scope; that isolated phrase does not define the strategic DDD concept.

Finding: there is substantial compatible ground and a limited explicit acknowledgment of DDD. There is insufficient evidence to claim that the historical set already established the full strategic/tactical discipline requested for exploration now.

### 6. Areas where DDD could be more explicitly formalized

These are investigation topics requiring Craig's decisions. The definitions are research aids, not requirements that every project implement every pattern.

#### Strategic concepts

| Topic | Working meaning | Future decision to investigate |
| --- | --- | --- |
| Ubiquitous Language | Shared domain vocabulary used in discussion and software. | How experts, names, examples, and model changes stay aligned. |
| Bounded Contexts | Explicit limits within which one model applies. | How to identify model/ownership boundaries without equating them to folders or processes. |
| Context Mapping | Record contexts and their actual relationships. | How consumers, suppliers, translation, and ownership are documented. |
| Domain ownership | Accountability for concepts, rules, and model changes. | Relationship between domain experts, technical owners, and local contracts. |
| Context-specific models | Different contexts may model a concept differently. | When translation is preferable to a shared universal type. |
| Shared Kernels | Deliberately shared model subsets between contexts. | Joint ownership, coordinated change, and limits on coupling. |
| Published Languages | Documented vocabulary for model interchange. | Schema ownership, compatibility, and translation responsibilities. |
| Anti-Corruption Layers | Translation protecting an internal model from another model. | When semantic isolation deserves more than a mechanical adapter. |

The [Evans-derived glossary](https://www.dddcommunity.org/resources/ddd_terms/) grounds language, context, and mapping terms. Evans's [indexed DDD reference](https://www.domainlanguage.com/wp-content/uploads/2016/05/DDD_Reference_2015-03.pdf) corroborates Shared Kernel, translation, and Published Language; full-document retrieval was unavailable. [Chapter 14 discussion with Evans](https://www.dddcommunity.org/uncategorized/ch14/) further addresses model sharing and translation. These sources do not grant adoption authority.

#### Tactical concepts

| Topic | Working meaning | Future decision to investigate |
| --- | --- | --- |
| Entities | Identity persists through attribute changes. | Identity scope, lifecycle, and persistence-ID mapping. |
| Value Objects | Meaning comes from values rather than identity. | Equality, validation, units, and immutability guidance. |
| Aggregates | Consistency boundaries around related domain state. | Which invariants must hold atomically, and boundary size. |
| Aggregate Roots | The designated entry to an aggregate. | Permitted references and mutation paths. |
| Domain Services | Domain behavior that lacks a suitable entity/value-object home. | Keep domain policy cohesive and independent of I/O orchestration. |
| Application Services | Coordinate use cases and external capabilities. | Transaction, retry, authorization, and publication responsibilities. |
| Repositories | Collection-like access to domain objects. | Which contracts represent aggregate access rather than generic data access. |
| Domain Events | Meaningful domain occurrences already completed. | Event ownership, ordering, publication timing, and failure handling. |
| Invariants | Conditions the model must preserve. | State valid boundaries and negative-path examples explicitly. |
| Factories | Encapsulate meaningful creation complexity. | When valid construction merits a factory rather than a simple constructor/function. |
| State transitions | Deliberate changes between domain states. | Commands, allowed operations, preconditions, and observable outcomes. |

The [DDD glossary](https://www.dddcommunity.org/resources/ddd_terms/) and Microsoft's official [tactical DDD overview](https://learn.microsoft.com/en-us/azure/architecture/microservices/model/tactical-domain-driven-design) support these definitions. Microsoft's [domain-event discussion](https://learn.microsoft.com/en-us/dotnet/architecture/microservices/microservice-ddd-cqrs-patterns/domain-events-design-implementation) distinguishes domain occurrences from integration publication. Its microservice/.NET implementation choices are contextual examples and are not imported into Craig Architecture.

Research interpretation: DDD can supply the model and consistency boundaries inside Clean Architecture, while Hexagonal ports isolate required external capabilities. An application service could load domain state through a repository port, invoke an invariant-preserving transition, and arrange persistence/publication through outer implementations. Aggregate and delivery semantics must be decided before that illustration becomes a rule. No base class, generic repository, event bus, microservice deployment, or event store is authorized by this study.

### 7. Potential tensions and unresolved architectural decisions

| ID | Evidence or tension | Current research disposition |
| --- | --- | --- |
| T1 | MAE permits direct adapter instantiation by services; Context Atlas forbids domain/service imports of concrete adapters even in exploration. | Historical tightening. Preserve both accounts; do not carry the early allowance forward by implication. |
| T2 | Context Atlas/Old Coots dependency diagrams include `inner layers -> inward-owned ports -> infrastructure adapters` under a source-dependency label. Prose says implementations depend on inward contracts. | Diagram/prose ambiguity. The illustrative diagram above follows the explicit prose; historical wording remains unchanged. |
| T3 | The early-stage deviations section follows a list of dangerous shortcuts with wording that “these shortcuts” may be transitional. Some listed dependencies are elsewhere forbidden. | Scope ambiguity in that paragraph; the non-negotiable rule is explicit. A future edition should clarify the referent rather than preserve contradictory readings. |
| T4 | MAE broadly prefers local guidance; later supplements allow tightening and require explicit exceptions for conflicts. | Exception ownership and the limits of exceptions need a clear approval rule. An explicit note alone must not be mistaken for permission to break the invariant. |
| T5 | Earlier projections “should always” be rebuildable; Koios adds “where practical.” MAE quick rules also associate canonical truth with durable, usually relational storage. | Determine universal principle versus context-specific recovery/storage assumptions. No conclusion that Koios abandoned canonical ownership. |
| T6 | The persistence supplement calls itself project-agnostic while prescribing an ORM/autogeneration shape and Python stack examples. | Reusable within a stated technology/problem scope; placement among generic standards and language/stack supplements remains open. |
| T7 | Older planning guidance contains concrete Git branch names, platform review commands, and slice mechanics; Koios more explicitly delegates these to bindings. | Decide the portable decomposition standard's boundary with provider/project workflow policy. Heuristic counts are not unresolved mandatory quotas. |
| T8 | Domain entities/value objects and a persisted-object foundation both appear in supporting guidance. | Distinguish domain identity/behavior from persistence inheritance. The persistence foundation does not establish a DDD domain base class. |
| T9 | Events, canonical/derived state, and determinism are established themes. Aggregate consistency and event delivery semantics are not. | Do not infer event sourcing, CQRS, cross-aggregate transactions, eventual consistency, or outbox requirements. |
| T10 | Reusable canon is copied across projects, with identical and diverged files. | Independent ownership/versioned adoption and downstream exception handling need design. Repository creation itself does not establish a distribution policy. |

T2 and T3 refer to [the target/dependency model][a-boundary] and [early-stage deviations][a-deviations]. T4 refers to [MAE local precedence][m-local] and [later contract constraints][a-template]. Other source pointers are supplied in the corresponding findings and the inventory.

### 8. Questions requiring Craig's clarification

These questions remain open. They do not block completing this authorized research phase and are not silently delegated to the researcher.

1. **DDD's role:** Should a future version explicitly name strategic and tactical DDD as a complementary discipline? Which guidance should be foundational, optional, or project-triggered?
2. **Ports terminology and diagrams:** Should the next version distinguish driving/inbound use-case ports from driven/outbound capability ports? How should all source-dependency diagrams express implementation versus runtime invocation unambiguously?
3. **Exceptions and exploration:** Who may approve deviations from implementation defaults, and how are they recorded without relaxing the non-negotiable dependency invariant? Should the older ambiguous transitional-shortcut wording be retired explicitly?
4. **Document ownership:** Which engineering standards belong in this independent repository, and which neighboring disciplines should retain separate authority with cross-references? Where should persistence/ORM/migration guidance sit?
5. **Canon versus bindings:** Which branch, platform-review, tooling, and CI packet details remain examples, supplements, or downstream bindings rather than portable requirements?
6. **Canonical state and recovery:** Is projection rebuildability unconditional, a qualified expectation, or a requirement with documented exceptions? What minimum recovery information should an exception preserve?
7. **DDD modeling depth:** What minimum explanation should a project give for its language, contexts, entity/value identity, invariants, aggregate boundaries, and transaction ownership? When is a simple model sufficient?
8. **Events:** What distinction should future guidance make among state transitions, domain events, integration events, and audit records? Which reliability/consistency decisions should always be left to the project?
9. **Versioned adoption:** How should projects pin a specification version, record bindings/deviations, and receive updates without automatically accepting every later document?
10. **Simba lessons:** Which of the [follow-on study's](simba-architecture-study.md) findings should become owner-reviewed modeling guidance: identity/capacity, first-class relationships, temporal semantics, contextual authority, or work lifecycles? Which belong in portable philosophy, supplements, or project bindings?

The corrected Simba source location is `K:\keven\codex_repo\studies`, with material under `studies\simba`. The original four-repository phase deferred implementation assessment. Craig subsequently authorized the [Simba follow-on study](simba-architecture-study.md), which now examines those source families and the supplied ChatGPT discussion draft. Its findings remain research, not adoption of the opinion or a new architectural standard.

## Notes Or Findings

The proposed directions and open questions remain exploratory. Architectural adoption requires an explicit decision by Craig within its stated scope.

Subsequent release-scope, core-profile, and approval-policy decisions are recorded in the authoritative documents linked from the repository README. Read the historical questions alongside those decisions; a question already resolved there is not reopened by its presence in this research record.

## Related Artifacts

- [craig architecture historical evolution](./craig-architecture-historical-evolution.md)
- [source inventory](./source-inventory.md)
- [simba architecture study](./simba-architecture-study.md)
- [README](../../README.md)

[m]: https://github.com/craigholland/multiagent_environment/blob/bb866853b2a05636eaa9a1e35ba72474ff1759ab/docs/Authoritative/Common/Specs/craig_architecture.md
[m-port]: https://github.com/craigholland/multiagent_environment/blob/bb866853b2a05636eaa9a1e35ba72474ff1759ab/docs/Authoritative/Common/Specs/craig_architecture.md#L225-L241
[m-principles]: https://github.com/craigholland/multiagent_environment/blob/bb866853b2a05636eaa9a1e35ba72474ff1759ab/docs/Authoritative/Common/Specs/craig_architecture.md#L204-L259
[m-local]: https://github.com/craigholland/multiagent_environment/blob/bb866853b2a05636eaa9a1e35ba72474ff1759ab/docs/Authoritative/Common/Specs/craig_architecture.md#L435-L439
[a]: https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/Architecture/Craig-Architecture.md
[a-invariant]: https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/Architecture/Craig-Architecture.md#L93-L164
[a-boundary]: https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/Architecture/Craig-Architecture.md#L184-L297
[a-layers]: https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/Architecture/Craig-Architecture.md#L344-L558
[a-di]: https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/Architecture/Craig-Architecture.md#L607-L697
[a-deviations]: https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/Architecture/Craig-Architecture.md#L311-L341
[a-ddd]: https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/Architecture/Craig-Architecture.md#L846-L873
[a-plan]: https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/Architecture/Craig-Architecture-Planning-And-Decomposition.md
[a-python]: https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/Architecture/Craig-Architecture-Python.md
[a-ai]: https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/Architecture/Craig-Architecture-AI-Guidance.md
[a-template]: https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/Architecture/Craig-Architecture-__ai__-Template.md
[a-canon]: https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/README.md
[ontology]: https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/Ontology/Documentation-Ontology.md
[examples]: https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/Architecture/example_ci_scripts/README.md
[o-ai]: https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/Architecture/Craig-Architecture-AI-Guidance.md
[o-plan]: https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/Architecture/Craig-Architecture-Planning-And-Decomposition.md
[o-persistence]: https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/Architecture/Craig-Architecture-Persistence-And-Migrations.md
[ci]: https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/CI/CI-Evidence-Model.md
[k]: https://github.com/craigholland/koios_cold/blob/e186358f0bd3c151e21a25ac0b434a9fa0f1b0e7/docs/Authoritative/Canon/Architecture/Craig-Architecture.md
[k-state]: https://github.com/craigholland/koios_cold/blob/e186358f0bd3c151e21a25ac0b434a9fa0f1b0e7/docs/Authoritative/Canon/Architecture/Craig-Architecture.md#L50-L54
[k-determinism]: https://github.com/craigholland/koios_cold/blob/e186358f0bd3c151e21a25ac0b434a9fa0f1b0e7/docs/Authoritative/Canon/Architecture/Craig-Architecture.md#L64-L68
