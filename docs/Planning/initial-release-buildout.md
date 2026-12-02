---
id: craig-architecture-initial-release-buildout
title: Craig Architecture Initial Release Buildout Plan
summary: Proposes a sequenced buildout of a comprehensive independent guide with agent comprehension, practical adherence, and local completeness as release criteria.
doc_class: planning
template_refs:
  metadata: base_metadata@1.0.0
  content: planning_content@1.0.0
status: active
created: 2026-12-02
last_reviewed: 2026-12-02
owners: [craig-holland]
tags: [planning, documentation, initial-release, agent-usability, adoption, source-coverage, independence]
related:
  - ../../README.md
  - ../Authoritative/Identity/initial-release-scope.md
  - ../Authoritative/Identity/core-profile-obligations.md
  - ../Authoritative/Identity/approval-and-deviation-policy.md
  - ../Authoritative/Canon/Ontology/Documentation-Ontology.md
  - ../studies/source-inventory.md
  - ../studies/craig-architecture-historical-evolution.md
  - ../studies/craig-architecture-research-findings.md
  - ../studies/simba-architecture-study.md
  - ../studies/simba-source-inventory.md
  - ./initial-release-source-disposition.json
  - ./buildout-status.md
  - ../Reviews/foundation-assessment.md
  - ../Reviews/architecture-source-reconciliation.md
  - ./architecture-decision-proposals.md
supersedes: []
---

# Craig Architecture Initial Release Buildout Plan

## Objective

Build a comprehensive, coherent first edition of Craig Architecture that an AI agent can understand in context and reasonably easily adhere to. Establish portable standards, practical procedures, appropriate supplements, discoverable local contracts, examples, verification, and reproducible downstream adoption.

The result is a top-level authoritative guide defined completely within this repository. Present its architecture directly, without framing it through older versions, other projects, or historical influences. Understanding and applying the guide must be possible without any other repository, publication, or authoring research record.

Success requires usable guidance as well as topic coverage: an agent can find applicable requirements, distinguish obligations from choices, execute bounded work through supported procedures, verify relevant outcomes, and recognize decisions outside its authority without repeatedly requiring Craig to relay routine work.

Craig approved this approach and authorized execution on 2026-12-02, including the proposed organization and work-package buildout. The plan is active execution intent. Approved scope, core obligations, approval rules, agent usability, and guide independence govern the work. New normative meaning and publication still follow their distinct approval boundaries. The [work status](buildout-status.md) records actual package progress; approval of the plan does not claim completion.

## Inputs

### Governing decisions

- [Repository purpose, ontology, and usability aim](../../README.md).
- [Comprehensive initial release scope](../Authoritative/Identity/initial-release-scope.md).
- [Minimum core obligations](../Authoritative/Identity/core-profile-obligations.md).
- [Approval and deviation policy](../Authoritative/Identity/approval-and-deviation-policy.md).
- [Local documentation ontology](../Authoritative/Canon/Ontology/Documentation-Ontology.md).

### Evidence and source baselines

The [four-project inventory](../studies/source-inventory.md), [historical study](../studies/craig-architecture-historical-evolution.md), [findings](../studies/craig-architecture-research-findings.md), and [Simba study/inventory](../studies/simba-source-inventory.md) establish authoring evidence only. Source versions are inputs for comparison, not automatic adoption of every source rule. Retain this provenance in planning/research records for coverage accountability. It is outside the guide's authority, consumer catalog, and required reading routes; the completed guide does not refer readers to these records for definitions, requirements, rationale, or examples.

| Source | Pinned baseline | Use |
| --- | --- | --- |
| Old Coots | `f64f8b75f266e39f1b57bcffd666a99bf7600391` | Primary portable canon; inspect Identity for reusable lessons and project examples. |
| Context Atlas | `8e9b8e41fe60850a6966eb9283bd55993bf4e76f` | Formalization and lineage; compare actual contents rather than names. |
| Multi-Agent Environment | `bb866853b2a05636eaa9a1e35ba72474ff1759ab` | Original evolutionary philosophy and runtime/project authority distinction. |
| Koios Cold | `e186358f0bd3c151e21a25ac0b434a9fa0f1b0e7` | Later lightweight adoption and refinements, with maturity qualification preserved. |
| Simba | Collection SHA-256 `97e87f46fb27ef59cbeb3e05b1dff86c6fd8d7bc432041807ba04309fc54856b` | Historical modeling cases and assessment of the supplied discussion draft; source stays read-only. |

The [source-disposition ledger](initial-release-source-disposition.json) tracks per-file work for Old Coots Canon/Identity, the other specified reference sets, and forty focused Simba sources. Entries began `unassessed`; current assessed dispositions name actual destinations and evidence. Suggested routing is an authoring aid. The ledger does not claim that all files have been close-read or incorporated. The complete Simba file manifest remains with its existing inventory.

### Current repository and execution assumptions

Approved decisions, local ontology/templates, contributor and reader routes, local contracts, a durable checker with regressions, a catalog, focused architecture guidance, and neutral component/change examples exist. Current outputs and remaining work are recorded in [work status](buildout-status.md). Published profiles and the comprehensive release package do not yet exist. The Owner separately authorized source hosting and the initial push to the GitHub repository; `origin` is configured. A formal versioned release is not established. Existing research paths remain stable and outside adopter routes.

Craig retains reserved approval. Codex can author and verify assigned documentation; independent review, maintainers, parallel capacity, and publication operators must be assigned explicitly. Roles below are responsibilities, not newly granted permissions or new agent appointments. Do not launch parallel agents or lanes without an authorized arrangement and known capacity.

## Proposed Work

### Independent guide and authoring evidence

Every reader-facing standard defines its subject, applicability, required behavior, rationale, and supported procedures locally. Supply complete local templates and self-contained examples. Existing pattern or technology names can be used where useful, with the needed explanation here. Avoid source-project terminology, comparisons with historical implementations, and references that make an external publication responsible for explaining a rule.

Authoring records can preserve source hashes, comparisons, and dispositions. These records establish coverage and research provenance, not authority over the guide. A `project-example` disposition retains research evidence only; a guide example must be independently understandable with its own domain, assumptions, and supporting artifacts in this repository.

Consumer navigation and profile resolution lead to local authoritative requirements and their local supporting artifacts. Separate maintainer research routes from that path. A complete snapshot must retain its meaning and usability with studies, the source ledger, external repositories, and external publications unavailable. Versioning and supersession remain supported lifecycle mechanisms; current guidance explains itself fully without requiring an earlier edition.

### Destination topology and ownership

Use document class as the outer organizational boundary and topic ownership within reusable canon. This is the approved destination model; create substantive artifacts as tasks need them, rather than empty directory scaffolding.

```text
README.md                          repository purpose and authority
AGENTS.md                          short entry instructions for work in this repository
__ai__.md                          local repository contract
docs/
  README.md                        class meanings, topic map, task reading routes
  Authoritative/
    Canon/
      Ontology/                    adopted ontology and versioned templates
      Architecture/                principles, responsibilities, dependencies, ports, composition
        LocalContracts/            __ai__.md guidance, reconciliation, verification semantics
      DomainModeling/              domain language, contexts, identity, history, behavior, work
      Persistence/                 portable state, transaction, recovery, migration principles
      IdentityAndAuthority/        domain-sensitive actor, authorization, accountability guidance
      AgenticDevelopment/          roles, skills, modes, protocols, workflows, materialization
      Planning/                    discovery, decomposition, task contracts, integration
      Verification/                behavioral/architectural checks and independent review
      CI/                          evidence, levels, execution, schemas and templates
      RepoManagement/              principals, operation/target authority, provider supplements
      Supplements/                 Python, ORM stack, established frontend/tool guidance
      Adoption/                    profile semantics, bindings, deviations, version upgrades
    Identity/                      governance and tool bindings of this repository itself
  Planning/                        this plan, task plans, work inventory
  Reviews/                         assessments and verification/review records
  Exploratory/                     unresolved design investigations
  Releases/                        actual shipment history and release records
  studies/                         maintainer research; outside adopter reading routes
profiles/                          machine-readable selection of canonical standards
templates/                         authoring aids linked to their normative owner
examples/                          standalone illustrative cases and adoption examples
tools/                             repository-owned documentation validation
catalog.json                       derived lookup from approved document metadata
```

Each rule has one live normative owner. Indexes, templates, examples, manifests, and runtime instructions refer to that owner and do not redefine it. A new canonical profile must reconcile its relationship to the initial decision records through scope and, where appropriate, explicit supersession. Do not leave duplicate evolving requirements in both places.

Maintain the existing ontology classes, lifecycle fields, kebab-case artifact IDs, separate `template_refs`, owners, related links, and explicit supersession. A catalog reflects metadata; it does not invent additional authority classes or use recency as precedence. Native machine artifacts are governed through their owning documents and schemas. New ontology axes require separate approval.

### Work package contract

For each package, prepare bounded task slices with objective, actual source/destination surfaces, acceptance criteria, nearest local contracts, verification commands, integration owner, review/approval boundary, and unresolved inputs. Classify source handling before rewriting. Proposed path families below are future outputs, not claims that they already exist.

The author/custodian owns integration of assigned slices. Craig approves normative bundles or explicitly delegates compatible changes; reserved subjects follow the approved policy. Independent review is identified as such only when actually performed. Task plans must reflect available capacity and cannot infer a standing multi-agent workflow.

### WP00 — Reconcile sources and preserve coverage

- **Inputs:** all pinned baselines, studies, approved decisions, and the seeded ledger.
- **Outputs:** assessed ledger entries and a `reviews` coverage assessment under `docs/Reviews/`; source comparisons and decision references where text changes meaning.
- **Work:** examine all 140 Old Coots Canon files and all 95 Identity files for portable meaning or project-only context; compare the other reference sets and route Simba examples. Exact duplicate content may share one assessment with comparison evidence, while retaining separate provenance rows.
- **Acceptance:** each entry has a justified disposition: incorporated, split, revised, superseded, retained as a project example in research, or excluded with rationale; unresolved items have an owner and a dependent gate. Incorporation names actual destinations and governing decisions. No portable material disappears merely because it came from outside Architecture. Reader-facing results stand on their own; source attribution and lineage stay in the authoring records.
- **Verification:** source refs/hashes, ledger completeness, destination existence when disposition claims completion, and consistency between per-file results and coverage totals.

### WP01 — Establish ontology, navigation, local governance, and checks

- **Outputs:** `docs/Authoritative/Canon/Ontology/`, repository entry documents and local contracts, `docs/README.md`, and a small documentation checker under `tools/` with its documented invocation and regression fixtures.
- **Work:** use the local ontology/template set, preserve its established meanings and independent versions, and verify its complete local reference closure. Define this repository's authoring, source-classification, navigation, and verification bindings. Establish how draft material stays visibly non-authoritative until adopted. Keep root agent instructions short and route to scoped requirements, with separate maintainer-only research navigation.
- **Acceptance:** an agent can identify its task's authority, read order, editing scope, applicable local contract, and actual check commands. Validate required metadata, class/template agreement, section structure, dates, IDs, exact link targets, and relevant fragments. Report the validation surface and limits honestly.
- **Tooling boundary:** select and document a portable checker and YAML parsing support before advertising commands. Do not claim complete YAML support for an unacknowledged subset. Tooling is repository-owned documentation support; no runtime framework or mandatory consumer dependency follows. Dependency choices outside the existing documentation-only scope need explicit disposition.
- **Review:** ontology-preserving adaptation is distinguished from semantic changes; Craig approves changes to ontology meaning and governance authority.

### WP02 — Write architecture foundations and component boundaries

- **Outputs:** focused standards under `Canon/Architecture/`, plus a neutral component/contract-map example under `examples/`.
- **Coverage:** applied philosophy; Clean Architecture, SOLID, and Hexagonal responsibilities; inward dependencies; inner-owned ports; DTO/error translation; explicit composition; canonical/derived ownership; deterministic inputs; Explore/Exploit; code cohesion and reviewability; logical components versus deployment.
- **Acceptance:** every diagram agrees with the approved dependency invariant. Explain runtime invocation separately. Preserve migration-friendly exploration while forbidding reversed dependencies. Include boundary-placement and substitution examples; avoid mandatory package names, containers, deployment architecture, or interfaces without consumers.
- **Source treatment:** use Old Coots portable canon and extract reusable component/contract-map lessons from Identity without universalizing its product capabilities.

### WP03 — Develop language-agnostic domain modeling and self-contained cases

- **Outputs:** `Canon/DomainModeling/`, pattern-selection guidance, and standalone examples.
- **Coverage:** strategic language/context ownership and mapping; tactical identity/values, aggregates/roots, invariants, domain/application services, repositories, factories, transitions and events; participant/capacity, meaningful associations, temporal characteristics, specialization, work identity/data, provenance, and behavior.
- **Acceptance:** each pattern explains the problem, applicability, semantics/invariants, representation alternatives, examples, and misapplications. State what the core requires when the concern exists. Explain cases as complete domains in this guide, without historical project names or external reading. No mandatory Party, RoleAssignment, Activity, inheritance tree, UUID-for-everything, or universal value-object taxonomy.
- **Review:** owner approval of the resulting normative bundle. Do not turn the supplied ChatGPT draft into adopted doctrine through citation or copying.

### WP04 — Specify state, persistence, consistency, and publication boundaries

- **Outputs:** `Canon/Persistence/` and cross-referenced integration guidance; technology mechanics are routed to WP11.
- **Coverage:** canonical ownership and projections; consistency/transaction boundaries; concurrency; effective versus recorded time where relevant; correction and preservation; persistence independence; schema integrity and migration governance; recovery and the state/message durability relationship.
- **Acceptance:** requirement language distinguishes universal obligations from feature-triggered requirements and implementation choices. A database row is not automatically an aggregate; an in-memory delay is not durable publication; creation timestamps are not a complete temporal model. Explain where projects must choose semantics rather than mandate an outbox, ORM, or bitemporal framework.
- **Decision gate:** settle new normative projection-recovery and temporal/delivery prescriptions before making the affected documents authoritative.

### WP05 — Specify identity, contextual authority, and accountability

- **Outputs:** `Canon/IdentityAndAuthority/` with links to the distinct RepoManagement and agentic authority owners.
- **Coverage:** enduring actor identity, authentication evidence, acting capacity, authorization inputs, resource relationships, privileged operations, authority freshness, audit attribution, and consequential-boundary checks.
- **Acceptance:** explain actor/resource/operation context and policy ownership without prescribing a single controller, product role roster, or provider. Provide complete positive and denied-operation examples, including stale/missing authority. Qualify source evidence in the authoring records; explain the adopted rule and rationale locally.
- **Review:** architectural and relevant security-oriented review; Craig approves new normative guidance or delegates a bounded compatible scope.

### WP06 — Make local AI contracts practical to maintain and follow

- **Outputs:** `Canon/Architecture/LocalContracts/`, versioned authoring aids under `templates/`, and maintained examples for a small subtree and a multi-boundary change.
- **Coverage:** discovery and parent scope; rules versus implementation facts; public surfaces; permitted dependencies; cross-folder assumptions; known gaps; runnable checks; verification freshness and trust limits; section reconciliation; changing a contract's governing meaning.
- **Acceptance:** owned areas are covered without boilerplate in every folder. An agent can determine whether a change fits the contract, requires ordinary reconciliation, or needs a governing decision. Examples show preserving an invariant rather than editing the contract to excuse a violation. Metadata-only freshness does not imply semantic review.
- **Integration:** apply the mechanism in this repository before broad authoring; keep schemas/examples aligned with ontology and the approved approval policy.

### WP07 — Consolidate portable agentic development

- **Outputs:** `Canon/AgenticDevelopment/` models, glossary, catalogs, protocol/workflow definitions, and portable templates/examples.
- **Coverage:** accountable parent versus bounded specialist; roles, skills, modes and protocols; workflow composition; capacity; delegation, escalation, handoff, materialization, traceability, drift, and validation. Preserve established role/skill/frontend catalogs where useful.
- **Acceptance:** distinguish portable semantics, project bindings, and runtime projections. Mode does not become role or protocol; Explore/Exploit maturity is not a runtime mode. Human/AI authority remains explicit. Define the portable model locally, with complete examples and explicit project-specific choices.

### WP08 — Specify discovery, planning, decomposition, and handoff

- **Outputs:** `Canon/Planning/`, task/intake templates, and a coherent worked change across a small capability.
- **Coverage:** inspect real owners/code/configuration/tests before designing; product-to-architecture-to-task guidance; acceptance and negative paths; dependency-aware sequencing, capacity, parent integration, hotspot/cohesion assessment, local contracts, and assembled-task review.
- **Acceptance:** a worker can identify scope, expected surfaces, preserved contracts, verification, integration owner, and decisions needed. Counts and size heuristics remain judgment aids. Branch naming and mandatory slice ladders remain project/provider bindings. The example reaches a coherent handoff without assuming unlimited parallel agents.

### WP09 — Consolidate verification, independent review, and evidence

- **Outputs:** `Canon/Verification/`, `Canon/CI/`, relevant agentic QA evidence references, schemas/templates, and example packets clearly labeled as examples.
- **Coverage:** behavior/invariants/negative paths; domain/orchestration/adapter/integration scope; visual/product review when applicable; whole-task scope; manifest-selected checks; checked versus review head; evidence/finalization and digest bases; skipped/blocked checks; author versus independent review; QA versus gate execution.
- **Acceptance:** evidence examples validate against their governing schemas and do not impersonate real review. Classify later deltas rather than assuming old passes cover new code. Documentation checks demonstrate what they detect and what remains semantic review. Core minimum evidence is distinct from optional detailed CI profiles and hosted-provider telemetry.

### WP10 — Consolidate repository operations and delivery authority

- **Outputs:** `Canon/RepoManagement/`, provider-specific supplements, and this repository's scoped operational binding.
- **Coverage:** principals, operations/targets, least privilege and provider enforcement, review/merge/release distinctions, branch targets, audit identity, delegated maintenance, and publication authority.
- **Acceptance:** portable meaning and project/provider implementation stay separate. Roles do not acquire privileges by being named in a document. Existing user authorization remains usable within scope; exceptions do not silently widen authority. No credentials, hosted mutation, real PR, tag, or release is required merely to author this guidance.

### WP11 — Produce language and technology supplements

- **Outputs:** appropriate subtrees under `Canon/Supplements/`, with source-to-destination mappings and contextual examples.
- **Coverage:** complete existing Python guidance; Protocol/ABC distinctions; modeling by boundary; packaging and import safety; public exports; explicit composition; test scopes; ORM/SQLAlchemy/Alembic mechanics; established TypeScript/frontend and tool-specific knowledge from source skills/bindings.
- **Acceptance:** every supplement identifies supported scope and practical mechanisms without redefining the core. Preserve proven breadth without claiming a complete language standard from a narrow skill note. No newly invented language framework or migration of source project implementations. Example commands name prerequisites and are tested in their stated fixture/context before being advertised as runnable.

### WP12 — Implement navigable adoption, profiles, and versioning

- **Outputs:** `Canon/Adoption/`, `profiles/`, `catalog.json`, project-binding/deviation templates, reading routes, compatibility mapping, and a standalone consumer example.
- **Coverage:** approved core and conditional obligations; supplementary profile selection; immutable version/commit binding; scope and gaps; local decisions/deviations; upgrade impact; document IDs, prerequisites, related links, supersession, and independent template/schema versions.
- **Acceptance:** catalog is derived from or checked against document metadata with one source of truth. Profile requirements resolve to actual local canonical documents; examples and research cannot become obligations accidentally. Consumer routes and the requirement closure stay within this guide and its local supporting artifacts. A consumer can pin and navigate a complete snapshot independently of external publications or previous editions. A later upstream release does not automatically change consumer obligations.
- **Review:** Craig approves normative profile contents and version/compatibility semantics. The publication destination and initial release label are resolved before actual packaging/publishing authorization.

### WP13 — Demonstrate agent comprehension, practical adherence, and readiness

- **Outputs:** a reproducible scenario/work packet set, observed review records under `docs/Reviews/`, corrected documentation/tooling, a coverage assessment, and a candidate artifact inventory. Actual release history is created only when shipment occurs.
- **Prerequisites:** integrated drafts and candidate authoritative content from all preceding packages; an explicitly assigned reviewer or walkthrough agent for independent observations. This preparation task does not launch that agent or assert its review occurred.
- **Trials:** run the scenarios below from a complete guide/consumer snapshot, with authoring studies, source-disposition records, historical projects, external publications, this chat, and private memory unavailable. Record artifacts read, applicability decisions, actions/checks, unnecessary escalations, ambiguities, omissions, and outcomes. Inspect links, profile resolution, and prose for external authority or historical framing as well as broken dependencies. Timing/read volume can inform improvements; no invented score or arbitrary time limit establishes conformance.
- **Acceptance:** every approved coverage area has substantive reviewed guidance; source dispositions are complete; core obligations trace to readable requirements and actionable procedures/evidence; material trial failures are corrected or explicitly dispositioned by the appropriate owner. A well-formed catalog or passing linter alone does not establish readiness.

### Initial release coverage map

| Approved coverage | Primary package(s) | Required result |
| --- | --- | --- |
| Architectural philosophy | WP02 | Focused portable principles and evolution guidance. |
| Clean Architecture, SOLID, Hexagonal | WP02 | Responsibilities, dependency/port/composition semantics and examples. |
| Language-agnostic domain modeling | WP03 | Strategic/tactical guidance with applicability and alternatives. |
| Identity, participation, history, and work modeling | WP03–WP05 | Self-contained cases for identity, history, work, relationships, and authority. |
| Component/integration architecture | WP02, WP04 | Public ownership/contracts and external/state integration boundaries. |
| Persistence/consequential changes | WP04, WP11 | Portable semantics plus scoped stack mechanisms. |
| Identity/authority/accountability | WP05, WP07, WP10 | Actor, application, agent, and repository authority remain distinct. |
| Local AI governance | WP01, WP06 | Usable governed contracts, examples, and actual checks. |
| Agentic development | WP07 | Portable models, workflows, catalogs, and downstream binding boundaries. |
| Planning/delivery | WP08 | Executable bounded work and assembled-task handoff guidance. |
| Verification/evidence | WP09 | Checks, reviews, schemas/examples, exact-state and trust limits. |
| Repository/release management | WP10, WP12 | Scoped operations, compatibility, and authorized release mechanisms. |
| Language/technology supplements | WP11 | Source-backed scope and practical guidance for established technologies. |
| Documentation/navigation/adoption | WP01, WP12, WP13 | Ontology-compliant navigable standards and demonstrated consumer use. |

### Adherence scenarios and observable evidence

| Scenario | What the agent must demonstrate |
| --- | --- |
| Adopt core for a small project | Find the pinned profile, establish a minimal binding and coherent local contract, identify relevant checks, and avoid creating unused layers, role frameworks, or mandatory DDD objects. |
| Add an external capability | Find the owner, define/extend an inner contract, choose outer composition and translation, preserve source direction, and verify substitution/failure behavior through a bounded example. |
| Change historically meaningful participation or work | Decide whether identity, role, association, effective time, authority, and consistency matter; document the domain choices and demonstrate a valid transition plus a rejected invalid operation. |
| Change code and reconcile a local contract | Distinguish current implementation facts from governing rules, update the affected sections, run actual checks, and avoid weakening the contract to excuse prohibited coupling. |
| Bind, deviate, or repair an adoption gap | Correctly classify an allowed choice, stronger compatible rule, applicable-requirement departure, and core gap; identify the right decision-maker and report conformance honestly. |
| Propose a standards change or version upgrade | Find affected source owners/consumers, classify semantic impact, supply review/validation evidence, preserve approval scope, and update a pinned binding deliberately. |

The trials evaluate useful action as well as comprehension. An agent must have sufficient procedural support to carry authorized routine work through verification and handoff, while recognizing material missing inputs and authority limits. Improve unclear routes, duplicated requirements, missing examples, and impractical checks before calling the guidance easy to adhere to.

## Sequencing

| Stage | Dependencies and delivery boundary |
| --- | --- |
| Preparation | This request records approved decisions, prepares this plan, and seeds the ledger. It does not complete the work packages. |
| Foundation | Plan execution is approved. Establish ontology, local governance, and actual validation through WP00/WP01 before wide authoring. Current implementation and checks are recorded in the work status. |
| Architecture | WP02 follows initial source triage and foundation. Its dependency/ownership semantics provide the integration anchor. |
| Modeling and operations | WP03, WP04, WP05, WP06, and WP07 draft against the foundation and architecture. Their dependencies and shared owners must be reconciled before any authorized parallel fan-out. |
| Delivery and assurance | WP08 uses architecture/local-contract/agentic semantics. WP09 integrates planning, contracts, and independent evidence expectations. WP10 applies the distinct operation-authority boundary. |
| Supplements and adoption | WP11 binds the relevant portable standards to technology. WP12 integrates IDs, profiles, catalog, consumer bindings, and compatibility across approved subjects. |
| Readiness | WP13 integrates all packages, closes source coverage, runs agent trials, and presents a reviewed candidate inventory to Craig. |
| Publication | Resolve and explicitly authorize exact version, source revision, destination, included artifacts, and permitted publishing actions. Execute a separately scoped release task, verify results, and only then record what shipped. |

Normative bundles follow the approved policy; coherent reviewed sets may receive one scoped approval. Routine changes covered by an actual assignment/delegation proceed without repeated requests. The plan creates no new delegation. Scope-specific uncertainty blocks only dependent actions; continue independent authorized work.

## Risks And Unknowns

| Item | Disposition and gate |
| --- | --- |
| Topology and rule ownership | The approach is approved; WP01/WP02 establish concrete homes and local contracts. Preserve existing research paths. |
| Historical diagram/deviation ambiguity | Approved inward-dependency/core decisions already govern. WP02 rewrites inconsistent diagrams and transitional wording accordingly, retaining provenance rather than reopening the invariant. |
| DDD and Simba prescriptions | Coverage is approved; representation-specific or stronger normative prescriptions still require WP03–WP05 review. Formal model adoption is not inferred from the discussion draft. |
| Projection recovery, temporal corrections, concurrency, and delivery guarantees | WP04 prepares explicit choices/conditional obligations and resolves their governing wording with Craig before affected canon is adopted. Avoid importing a single application's guarantees as universal rules. |
| Tooling/parser and catalog/profile formats | WP01/WP12 select/document implementation choices within task scope; semantics/ontology changes follow reserved approval. A proposed command or manifest does not count as an executed check. |
| Reviewer and parallel capacity | No independent reviewer or standing parallel lanes are currently appointed. Assign them explicitly when execution is authorized; preserve parent accountability and record actual review independence. |
| Supplement completeness | WP11 records coverage inherited from actual sources. Existing frontend skill notes do not prove comprehensive standards for every language or framework. |
| Independent authority and self-contained adoption | The guide supplies its required definitions, rationale, requirements, procedures, templates, profiles, and examples locally. Source names, provenance, and historical comparisons stay in maintainer authoring records. WP01/WP12/WP13 verify the guide's complete local closure and its usability with all authoring research and external repositories/publications unavailable. |
| Source availability and packaging | Original source repositories and Simba stay read-only. Do not republish raw source/asset collections. Candidate artifact selection and research availability are explicit before publication. |
| Release version, distribution, operators, and authority | Source hosting and the initial push were separately authorized and completed. Formal release version/distribution and later publishing actions remain separately scoped. Resolve before the relevant action without blocking independent drafting. |

## Exit Criteria

This plan is approved and active. Execute its package outputs, acceptance criteria, dependencies, and authority boundaries, tracking actual progress in the work status. Unresolved normative questions retain their dependent gates; independent authorized work continues.

The documentation buildout reaches a release-ready candidate only when:

1. Every approved scope area has substantive, coherent guidance with one normative owner per rule and appropriate reviewed/adopted status.
2. Every source-ledger entry has a justified completed disposition and actual destination/evidence where claimed; source repositories remain unchanged.
3. The adopted ontology, class/body templates, metadata, IDs, links/fragments, related/supersession references, local contracts, catalogs, profiles, and examples pass their actual configured checks.
4. Core obligations and feature-triggered semantics have clear applicability, procedures, examples, and observable evidence. The profiles do not mandate unused models or accidental tool choices.
5. Agent trials demonstrate comprehension and practical adherence; material misunderstandings, unnecessary escalation, missing steps, and ineffective checks are corrected or explicitly dispositioned. Independent review is evidenced when claimed.
6. A consumer can reconstruct the adopted scope and pinned version and apply the guide from a complete snapshot, with all authoring research, external repositories/publications, previous editions, and chat context unavailable. Required references resolve locally; rule explanations and examples stand on their own, with no historical-influence framing or inherited external authority.
7. Compatibility/version implications, material contradictions, review findings, and required decisions have explicit dispositions. Review and approval refer to the candidate state; later deltas are assessed.
8. Craig receives the source coverage, actual verification and review evidence, residual limitations, and exact candidate inventory for content/release decisions. Content approval does not imply publication authorization.

Verification is recorded per actual increment in review artifacts. Foundation and architecture assessments distinguish implemented checks and explanatory examples from independent reviews and agent trials that have not occurred. Do not populate future verification blocks with invented results.

## Related Artifacts

- [Repository purpose, ontology, and adherence aim](../../README.md)
- [Approved release scope](../Authoritative/Identity/initial-release-scope.md)
- [Approved core obligations](../Authoritative/Identity/core-profile-obligations.md)
- [Approved approval/deviation policy](../Authoritative/Identity/approval-and-deviation-policy.md)
- [Source-disposition ledger](initial-release-source-disposition.json)
- [Buildout work status](buildout-status.md)
- [Foundation author assessment](../Reviews/foundation-assessment.md)
- [Architecture source reconciliation](../Reviews/architecture-source-reconciliation.md)
- [State guarantee proposals](architecture-decision-proposals.md)
- [Historical evolution](../studies/craig-architecture-historical-evolution.md)
- [Four-project source inventory](../studies/source-inventory.md)
- [Research findings and open questions](../studies/craig-architecture-research-findings.md)
- [Simba study](../studies/simba-architecture-study.md)
- [Simba source inventory](../studies/simba-source-inventory.md)
