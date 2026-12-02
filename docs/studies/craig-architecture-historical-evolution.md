---
id: craig-architecture-historical-evolution
title: "Craig Architecture: historical evolution"
summary: "Compares the documented evolution of Craig Architecture across four pinned project snapshots."
doc_class: reviews
template_refs:
  metadata: base_metadata@1.0.0
  content: general_content@1.0.0
status: active
created: 2026-12-02
last_reviewed: 2026-12-02
owners: [craig-holland]
tags: [architecture, historical-analysis, source-comparison]
related:
  - "./source-inventory.md"
  - "./craig-architecture-research-findings.md"
  - "../../README.md"
supersedes: []
---

# Craig Architecture: historical evolution

## Context

Status: research for Craig's review; not architectural canon. Inspected on 2026-12-02. Craig Holland retains final architectural authority.

This study follows the four-project sequence supplied by Craig. It compares exact committed `development` snapshots, rather than the local working trees or whichever document happens to be newest. The [source inventory](source-inventory.md) records commits, recursive coverage, comparisons, and access limits. The [findings](craig-architecture-research-findings.md) distinguish evidence from interpretation and decisions still open.

## Content

### What the sequence establishes

Craig Architecture develops from a concentrated account of architectural intent and evolutionary development into a family of separately owned philosophy, implementation, planning, contract, and verification documents. Its enduring concerns include stable domain meaning, replaceable mechanisms, canonical state, explicit behavior, reviewable change, and understandable collaboration between humans and AI. Describing it only as a combination of named architectural patterns would miss much of that working philosophy.

The strongest observed refinement is the distinction between provisional responsibility placement and prohibited outward dependencies. The earliest inspected document permits coupling that later documents explicitly forbid. That is a meaningful historical change, not a difference to erase through synthesis. [MAE ports guidance][m-ports]; [Context Atlas invariant][a-invariant].

| Stage | Inspected development commit | Character of the evidence |
| --- | --- | --- |
| Multi-Agent Environment (MAE) | `bb866853b2a05636eaa9a1e35ba72474ff1759ab` | Concentrated architectural philosophy, evolutionary targets, AI guidance, and project-specific neighboring specifications. |
| Context Atlas | `8e9b8e41fe60850a6966eb9283bd55993bf4e76f` | Explicit invariants and consumer-owned ports; separated language, planning, AI, and contract supplements; neighboring portable disciplines. |
| Old Coots | `f64f8b75f266e39f1b57bcffd666a99bf7600391` | Retained core and Python text, with expanded persistence, contract maintenance, workflow, QA, and CI evidence standards. |
| Koios Cold | `e186358f0bd3c151e21a25ac0b434a9fa0f1b0e7` | Lightweight architectural adoption for a young game/prototype, supplemented by project bindings. |

These are the versions examined, not asserted dates of invention. Source metadata, repository commit dates, and actual adoption are different evidence. Limited path-history inspection corroborates document movement and separation; this is not an exhaustive reconstruction of every prior revision or approval conversation.

### 1. MAE: mature destination and a practical route toward it

The [principal specification][m-core] explains two complementary goals: define the mature architectural destination and help AI-assisted greenfield work move toward it. It explicitly resists a rigid framework. Its stable core should survive changes to storage, interfaces, and infrastructure.

The document assigns delivery translation to interfaces, orchestration and transaction coordination to services, deterministic rules and invariants to the domain, and persistence/integrations to infrastructure. It recognizes that early services may temporarily contain emerging domain logic. Canonical state is distinguished from rebuildable caches, summaries, search indexes, and embeddings. Explicit state transitions and reproducibility support debugging, simulation, and tests. [MAE responsibilities and system principles][m-responsibilities].

SOLID, Clean Architecture, Ports and Adapters, event-oriented design, and maintainability are named inspirations. They are accompanied by concrete anti-goals: premature perfect layering, maximum abstraction, framework-centered design, oversized changes, and cleverness that obscures meaning. The evolutionary philosophy is substantive: architectural maturity should emerge through small, understandable improvements rather than through a complete package hierarchy imposed before discovery.

#### AI collaboration is present from the beginning

Local `__ai__.md` guidance, selective file indexes, verification contracts, and drift signals already appear inside the main specification. These give contributors nearby constraints and feedback. Small PRs and semantic decomposition support human review as well as agent execution. They are part of the original account, not later CI inventions. [MAE collaboration][m-ai]; [MAE decomposition and evolution][m-evolution].

The neighboring [target-project engagement model][m-engagement] distinguishes bootstrap authorship from adopted project authority. Once adopted, target-project documents govern implementation; MAE's runtime guidance does not silently replace them. The topology and shared-layer specifications separately govern MAE's applications and narrow shared packages. Those concrete Router/Worker/Team Lead arrangements are evidence of project bindings, not universal requirements for Craig Architecture.

#### Historical limits and ambiguities

The early layer diagram visually proceeds from domain to infrastructure. Its prose favors infrastructure independence but describes that separation as gradual, and its ports section explicitly permits services to instantiate adapters during early development. The later architecture's unconditional rule cannot honestly be attributed to this source without qualification. [MAE target and domain descriptions][m-target]; [MAE early adapter allowance][m-ports].

The document also broadly prefers a local rule over a general guideline. Later contract guidance constrains that discretion. This is a refinement of authority handling as well as code structure.

### 2. Context Atlas: explicit invariants and separated responsibilities

The [Context Atlas core][a-core] describes an AI-enabled applied philosophy, rather than a competing grand architectural theory. It sharpens the original evolutionary intent with the distinction between migration-friendly provisional structures and migration-resistant entanglement of stable behavior.

#### Responsibility may be provisional; source dependencies remain inward

The non-negotiable invariant forbids inner layers from depending on outer implementation details even during exploration. A simple emerging data structure may temporarily live beside orchestration. Domain imports of ORM models, UI requests, HTTP clients, or provider SDKs are forbidden. Stable rules should move inward as their meaning becomes understood. [Invariant and Explore/Exploit][a-invariant].

`Explore` and `Exploit` describe the maturity of resources such as policies, objects, workflows, contracts, and documents. The distinction is qualitative architectural judgment. It is not a numeric score or a repository-wide switch. Exploration minimizes commitments and dependency surface; exploitation clarifies ownership, naming, invariants, tests, and reuse.

#### Ports become an explicit architectural responsibility

The target model distinguishes delivery, application, domain, ports/contracts, and infrastructure/provider adapters. These are responsibilities; exact package names are optional. Ports belong to the inner consumer that needs a capability. Their vocabulary should describe the system's needs, with adapters translating vendor, transport, and persistence representations at the boundary. [Responsibilities, translation, and ownership][a-boundaries].

This develops the earlier interface example into an explicit mechanism of dependency inversion. A service may invoke an injected adapter at runtime while depending in source only on the inward-owned contract. Outer startup, CLI, server, worker, job, or test setup selects implementations. Manual wiring is a legitimate starting point; dependency injection does not imply a container. Inner service locators and global lookup undermine that clarity. [Composition guidance][a-composition].

One diagram remains ambiguous: the section labeled dependency direction includes an arrow from inward-owned ports toward infrastructure adapters. Its surrounding prose forbids the corresponding source dependency. The study records the inconsistency rather than treating the diagram as permission or silently editing the historical source.

#### Language-specific implementation is separated from philosophy

The core expressly declares itself language-agnostic. Its [Python supplement][a-python] supplies implementation defaults: installable `src` layouts, explicit package ownership, curated public exports, standard-library domain types, boundary DTO mapping, narrow `typing.Protocol` contracts, explicit injection, circular-import discipline, differentiated tests, and tooling.

The Protocol preference is now explicit and justified by structural typing and low inheritance pressure. ABCs remain useful for shared behavior or nominal semantics. Protocols are a Python expression of some ports, not the architectural definition of a port. Python layout, `__init__.py`, Ruff, mypy, pytest, and approximate module-size thresholds cannot be promoted into language-neutral invariants merely because this supplement supplies them.

#### Planning and local contracts become distinct supplements

The [planning supplement][a-planning] assigns meaning to Epic, Story, Task, and PR levels; identifies code-touch scope, ownership, sequencing, review boundaries, and likely integration hotspots; and treats code shape as architectural. Numerical sizes are heuristics. MAE's rough two-to-three-story epic guidance becomes about five stories here, illustrating refinement rather than a timeless quota.

The [AI guidance][a-ai] and [local-contract template][a-template] make repository guidance more explicit and inspectable. The template separates purpose, rules, dependencies, exports, file responsibilities, unresolved gaps, cross-folder assumptions, and runnable verification. `Last Verified (CI)` records technical verification, not architectural or human approval. Local guidance may tighten canon; conflicts and exceptions must be explicit.

The example scripts provide inspectable reference enforcement for ownership freshness, contract structure/execution, import boundaries, and verification metadata. Their [README][a-examples] explicitly rejects treating them as universal drop-in CI or a proof of architectural correctness.

#### Neighboring canon is independently meaningful

The [Canon index][a-canon] separates reusable material from `Identity` bindings and forward-looking planning. Its neighboring disciplines have their own responsibilities:

- [AgenticDevelopment][a-agentic] defines actors, roles, skills, modes, protocols, delegation, capacity, materialization, validation, and drift. Its operational modes are distinct from architecture's resource-maturity judgment of Explore/Exploit.
- [RepoManagement][a-repo] defines principals, operation/target authorization, branch-target policy, audit identity, and provider supplements. Tool capability alone is not repository authority.
- [Ontology][a-ontology] governs document meaning, trust, precedence, and safe use, with separately versioned metadata/content templates. A review is evidence; a plan is execution intent; an exploratory study does not become binding truth through its placement or recency.

The Architecture index explicitly directs contributors to read AgenticDevelopment alongside it. These disciplines should not be folded into the main architecture specification simply because they support the same engineering practice.

### 3. Old Coots: retained architecture, stronger operational standards

Git blob comparison establishes that the principal architecture and Python supplement are byte-for-byte identical to Context Atlas at the selected commits. Their shared blob IDs are respectively `9028db66ce19be88afa33b947b637d08265def42` and `906f3a438cd8fc40b71b5f534bdb603bb0268577`. Filenames or document lengths were not used as a substitute for comparison.

The changes occur elsewhere:

| Supporting surface | Observed change from Context Atlas | Implication |
| --- | --- | --- |
| Architecture index | Adds a persistence/migration companion and its read-order position. | Additional engineering depth without rewriting the core philosophy. |
| AI guidance and local-contract template | Add Rule 0: reconcile the changed section as current truth; rewrite, move, merge, or remove stale statements. | Updating an owner file is a semantic maintenance task, not append-only history or timestamp refresh. |
| Planning/decomposition | Adds final whole-task CI review, exact base/head coverage, skipped/blocked checks, and evidence-delta treatment. | A passing last slice does not establish readiness of the assembled task. |
| CI canon | Adds evidence, check levels, agent execution, templates, manifest, and schemas. | Verification gains durable machine-readable scope and provenance. |
| AgenticDevelopment | Introduces workflow composition/recipes, expanded role and skill catalogs, QA evidence, and QA/Coordinator authority aids. | Execution, independent assessment, gate verification, and final authority are made more distinct. |

These changes are supported by [Old Coots AI guidance][o-ai], [planning][o-planning], [CI][o-ci], and [workflow model][o-workflow]. The inventory records the detailed comparison, including unchanged example scripts and ontology files.

#### Persistence and migrations

The [persistence supplement][o-persistence] requires a canonical metadata surface, explicit model registry, import-safe model definitions, stack-approved migration autogeneration, and review of generated changes. Autogeneration is not a substitute for reviewing data migrations, constraints, identity mappings, or downgrade behavior. Migration-history resets require explicit authorization.

Its stated scope is relational ORM/generated migrations, with SQLAlchemy/Alembic-style details and a conditional persisted-object foundation. It is project-agnostic within that scope, not evidence that every Craig-style system requires SQLAlchemy, Alembic, relational persistence, or one domain base class. Its model-module import restrictions are also narrower than a prohibition on adapter mapping to domain types.

#### CI evidence and authority

The [evidence model][o-evidence] records what ran, against which commit, by which actor, with exact commands, working directories, results, skipped/blocked reasons, and artifact hashes. The checked implementation commit and a later evidence-containing commit are distinguished. Separate finalization addresses the self-reference problem when evidence is committed to the branch it verifies. The inspected schema identifies `ci-evidence-v2` and `ci-finalization-v1`.

The [check-level model][o-levels] scales verification across Task, Story, Epic, and Release. The [agent execution model][o-execution] selects checks through a downstream manifest and does not let a missing manifest become improvised policy. Local evidence can replace hosted CI for an adopted gate; a hosted provider is not universally required.

Evidence does not grant product acceptance, merge permission, release authority, secret access, deployment authority, or final risk acceptance. The QA evidence and Coordinator models further distinguish independent review from gate verification. This operational precision supplements the architectural philosophy rather than turning all governance into dependency rules.

### 4. Koios Cold: early adoption with explicit boundaries

Craig's assignment identifies Koios as an early game-design/prototyping project. Its [core reference][k-core] and five nearby documents form a lightweight adoption set, not a complete production specification or evidence of intentional universal simplification.

The text retains inward dependency direction, clear responsibilities, consumer-shaped contracts, outer composition, qualitative maturity, canonical state/projections, deterministic transitions, cohesive modules, small public surfaces, and deliberate evolution. It explicitly explains that runtime calls through a port do not reverse source dependencies. It also makes time, random state, observations, units, rounding, ordering, and failures visible where reproducibility needs them.

Its shorter [Python guidance][k-python] still prefers Protocols, permits justified ABCs, keeps external DTOs outside the core, and treats size thresholds as judgment prompts. Planning, AI guidance, and local contracts retain full-task review, freshness, contract reconciliation, and honest verification limits. The local-contract document no longer needs a copied long template to explain those responsibilities.

The [development profile][k-profile] separately binds Python semantic simulation and Godot presentation/continuous physics, with explicit commands, queries, and events. That project-specific runtime direction is not universal architecture. The profile also warns that detailed design/asset collections are not guaranteed to be published in every clone. This study did not republish those local collections.

There are nuances to preserve: Koios says projections should be rebuildable where practical; earlier text states rebuildability more absolutely. Its planning supplement leaves branch mechanics to project bindings more explicitly than the older prescribed branch-name examples. These are observed differences requiring context, not automatic amendments to future cross-project canon.

### 5. Enduring themes and limits of continuity

| Theme | Continuity and qualification |
| --- | --- |
| Stable domain meaning | Present throughout; later guidance sharpens ownership, translation, and prohibited coupling. |
| Replaceable outer mechanisms | Present throughout as intent; unconditional dependency protection is clearest from Context Atlas onward. |
| Evolutionary development | Present throughout; Explore/Exploit adds resource-level judgment and migration-friendly criteria. |
| Canonical state and projections | Present throughout; rebuildability wording and concrete storage assumptions vary. |
| Deterministic, explicit behavior | Present throughout; Koios gives additional simulation-oriented input and unit clarity. |
| Reviewable increments and code shape | Present throughout; separate planning guidance grows into integration and whole-task evidence requirements. |
| Human/AI collaboration | Present throughout; nearby guidance matures into maintained contracts with explicit trust limits. |
| Avoid unnecessary machinery | Present throughout: no maximum abstraction, mandatory container, universal package tree, or pattern checklist. |
| Language-neutral philosophy | Formal separation is explicit in Context Atlas and later; MAE's concentrated document does not already contain the later Python supplement. |

DDD-compatible concepts include entities, value objects, domain policies/services, invariants, repositories, vocabulary ownership, and state transitions. Context Atlas and Old Coots explicitly mention DDD in their closing description, but do not develop a strategic/tactical DDD standard. A passing use of “bounded context” in skill attachment is not adoption of the DDD pattern. Event-oriented inspiration is not proof of a domain-event model or event-sourced persistence. See the [DDD analysis and questions](craig-architecture-research-findings.md).

The next authoritative version remains a separate decision. This research preserves the lineage, identifies tensions, and supplies discussion inputs; it does not approve a synthesis, a DDD framework, or downstream migrations.

## Notes Or Findings

The comparisons are assessment evidence for the inspected snapshots. They inform architectural discussion and do not adopt a new specification.

## Related Artifacts

- [source inventory](./source-inventory.md)
- [craig architecture research findings](./craig-architecture-research-findings.md)
- [README](../../README.md)

[m-core]: https://github.com/craigholland/multiagent_environment/blob/bb866853b2a05636eaa9a1e35ba72474ff1759ab/docs/Authoritative/Common/Specs/craig_architecture.md
[m-ports]: https://github.com/craigholland/multiagent_environment/blob/bb866853b2a05636eaa9a1e35ba72474ff1759ab/docs/Authoritative/Common/Specs/craig_architecture.md#L225-L241
[m-responsibilities]: https://github.com/craigholland/multiagent_environment/blob/bb866853b2a05636eaa9a1e35ba72474ff1759ab/docs/Authoritative/Common/Specs/craig_architecture.md#L130-L259
[m-ai]: https://github.com/craigholland/multiagent_environment/blob/bb866853b2a05636eaa9a1e35ba72474ff1759ab/docs/Authoritative/Common/Specs/craig_architecture.md#L36-L106
[m-evolution]: https://github.com/craigholland/multiagent_environment/blob/bb866853b2a05636eaa9a1e35ba72474ff1759ab/docs/Authoritative/Common/Specs/craig_architecture.md#L263-L371
[m-target]: https://github.com/craigholland/multiagent_environment/blob/bb866853b2a05636eaa9a1e35ba72474ff1759ab/docs/Authoritative/Common/Specs/craig_architecture.md#L110-L182
[m-engagement]: https://github.com/craigholland/multiagent_environment/blob/bb866853b2a05636eaa9a1e35ba72474ff1759ab/docs/Authoritative/Common/Specs/target_project_engagement_model.md
[a-core]: https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/Architecture/Craig-Architecture.md
[a-invariant]: https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/Architecture/Craig-Architecture.md#L93-L164
[a-boundaries]: https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/Architecture/Craig-Architecture.md#L184-L297
[a-composition]: https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/Architecture/Craig-Architecture.md#L607-L697
[a-python]: https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/Architecture/Craig-Architecture-Python.md
[a-planning]: https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/Architecture/Craig-Architecture-Planning-And-Decomposition.md
[a-ai]: https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/Architecture/Craig-Architecture-AI-Guidance.md
[a-template]: https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/Architecture/Craig-Architecture-__ai__-Template.md
[a-examples]: https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/Architecture/example_ci_scripts/README.md
[a-canon]: https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/README.md
[a-agentic]: https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/AgenticDevelopment/README.md
[a-repo]: https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/RepoManagement/README.md
[a-ontology]: https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/Ontology/Documentation-Ontology.md
[o-ai]: https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/Architecture/Craig-Architecture-AI-Guidance.md
[o-planning]: https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/Architecture/Craig-Architecture-Planning-And-Decomposition.md
[o-persistence]: https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/Architecture/Craig-Architecture-Persistence-And-Migrations.md
[o-ci]: https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/CI/README.md
[o-evidence]: https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/CI/CI-Evidence-Model.md
[o-levels]: https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/CI/CI-Check-Level-Model.md
[o-execution]: https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/CI/CI-Agent-Execution-Model.md
[o-workflow]: https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/AgenticDevelopment/Workflows/Workflow-Model.md
[k-core]: https://github.com/craigholland/koios_cold/blob/e186358f0bd3c151e21a25ac0b434a9fa0f1b0e7/docs/Authoritative/Canon/Architecture/Craig-Architecture.md
[k-python]: https://github.com/craigholland/koios_cold/blob/e186358f0bd3c151e21a25ac0b434a9fa0f1b0e7/docs/Authoritative/Canon/Architecture/Craig-Architecture-Python.md
[k-profile]: https://github.com/craigholland/koios_cold/blob/e186358f0bd3c151e21a25ac0b434a9fa0f1b0e7/docs/Authoritative/Identity/development_profile.md
