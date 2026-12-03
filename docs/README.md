---
id: craig-architecture-documentation-navigation
title: Documentation Navigation
summary: Provides short task routes through the independent guide and separates adoption
  from repository maintenance.
doc_class: authoritative
template_refs:
  metadata: base_metadata@1.0.0
  content: authoritative_content@1.0.0
status: active
created: '2026-12-02'
last_reviewed: '2026-12-03'
owners:
- craig-holland
tags:
- navigation
- task-routes
- adoption
- buildout
related:
- ../README.md
- Authoritative/Identity/core-profile-obligations.md
- Authoritative/Canon/Ontology/Documentation-Ontology.md
- ../tools/README.md
- Authoritative/Canon/Architecture/README.md
- ../examples/component-contract-map.md
- Authoritative/Canon/DomainModeling/README.md
- ../templates/domain-model-decision.md
- Authoritative/Canon/Persistence/README.md
- Authoritative/Canon/IdentityAndAuthority/README.md
- Authoritative/Canon/Architecture/LocalContracts/README.md
- Authoritative/Canon/AgenticDevelopment/README.md
- Authoritative/Canon/Planning/README.md
- Authoritative/Canon/Verification/README.md
- Authoritative/Canon/CI/README.md
- Authoritative/Canon/RepoManagement/README.md
- Authoritative/Canon/Supplements/README.md
- Authoritative/Canon/Adoption/README.md
- Authoritative/Canon/DomainModeling/semantic-type-ownership.md
- Authoritative/Canon/Persistence/record-identity-standard.md
- Authoritative/Canon/Supplements/Python/implementation-standard.md
supersedes: []
---

# Documentation Navigation

## Purpose

Help readers find applicable requirements and a next action without reading the entire collection for each task.

## Scope

The supplied collection includes focused architectural, modeling, persistence, authority, local-contract, agentic, planning, verification, repository and selected technology guidance, with practical aids and self-contained examples. Use the matching task route and actual project owners.

The core selection and compatibility policy are approved. The collection release is unassigned. For formal adoption, bind an immutable snapshot and state actual applicability, gaps and evidence. Optional language/runtime fixtures and diagnostic checkers retain their own tested scope and proof limits.

## Binding Decisions

### Choose a task route

Choose the objective closest to today's work: [understand the philosophy](#understand-the-philosophy-or-use-one-practice), [design a component](#design-a-small-component), [implement Python behavior](#implement-python-behavior), [add persistence](#add-persistence), [use local AI contracts](#use-local-ai-contracts), [review a change](#review-an-assembled-change), [plan schema or data evolution](#plan-schema-or-data-evolution), or [organize agent work](#organize-bounded-agent-work).

Start with the named owners and the actual project inputs: the assignment, applicable contracts or conventions, and affected source, tests or evidence. Use deeper reading when its condition applies or you need an example. Keep every applicable obligation. Related links are not a compulsory reading list, and a language, tool or link does not select a standard.

#### Understand the philosophy or use one practice

- **Start:** Use the [root introduction](../README.md) for the mental model and booking illustration. Read [proportionate structure](Authoritative/Canon/Architecture/principles.md#proportionate-structure) if deciding how much separation the work needs.
- **Add when:** To use one practice, find its owner and prerequisites in [Adoption routes](Authoritative/Canon/Adoption/README.md#pick-a-practice-for-the-problem). For a core conformance claim, take the separate [formal-adoption route](#bind-or-assess-formal-adoption).
- **Stop when:** You can identify one useful next action, such as naming who owns the booking rule and checking it without the database. Using one practice does not claim core conformance.

#### Design a small component

- **Start:** Read [define the public boundary](Authoritative/Canon/Architecture/components-and-contracts.md#define-the-public-boundary) and [source dependencies and runtime calls](Authoritative/Canon/Architecture/boundaries-and-composition.md#source-dependencies-and-runtime-calls) beside the actual behavior and neighboring contracts.
- **Add when:** If the component owns a new or changed business rule, resolve its [invariants](Authoritative/Canon/DomainModeling/invariants-and-aggregates.md). If an external representation crosses the seam, read [translation](Authoritative/Canon/Architecture/boundaries-and-composition.md#translation).
- **Stop when:** You can sketch owners, public behavior, inward dependencies and a check of the rule or boundary failure. The [worked component map](../examples/component-contract-map.md) is an aid, not a required new document or folder layout.

#### Implement Python behavior

- **Start:** Inspect the actual implementation binding, governing domain behavior and affected code/tests. Use [semantic type ownership](Authoritative/Canon/DomainModeling/semantic-type-ownership.md#choose-the-owner-by-meaning-and-consumers) to separate native meaning, boundary representations and private execution state.
- **Add when:** For code covered by the explicitly selected [Python implementation standard](Authoritative/Canon/Supplements/Python/implementation-standard.md), apply native type ownership, centralized domain errors, consolidated consumer Protocols, absolute imports and meaningful Google-style production docstrings. Read [models, wiring and tests](Authoritative/Canon/Supplements/Python/models-wiring-and-tests.md) for a changed validation or composition boundary, and [packages and contracts](Authoritative/Canon/Supplements/Python/packages-and-contracts.md) for a changed package or public import surface.
- **Stop when:** Owners, wiring and failure behavior are clear and the affected checks demonstrate the promised behavior. Use the [Python example commands](../examples/python/README.md#setup-and-tested-commands) only as a worked sample in that stack.

#### Add persistence

- **Start:** Read [what the storage consumer needs](Authoritative/Canon/Persistence/storage-contracts.md#define-what-the-consumer-needs) and [who owns the state](Authoritative/Canon/Persistence/state-ownership-and-projections.md#identify-authority-by-meaning) beside the actual model, store and consistency promise.
- **Add when:** Apply the [Record Identity Standard](Authoritative/Canon/Persistence/record-identity-standard.md#technical-requirements-in-the-selected-scope) only for a scope that selected it, including independent record identities. For coordinated writes, [name the real commit boundary](Authoritative/Canon/Persistence/transactions-and-concurrency.md#name-the-commit-boundary). Where the [transaction ownership and lifetime standard](Authoritative/Canon/Persistence/transactions-and-concurrency.md#transaction-ownership-and-resource-lifetime-standard) is selected, apply its shared participation, resource release before external I/O, fresh-state revalidation, cleanup and [uncertain-commit handling](Authoritative/Canon/Persistence/transactions-and-concurrency.md#nested-scopes-read-only-work-and-failure). Use the [ORM mapping](Authoritative/Canon/Supplements/Python/orm-and-migrations.md#transactionsession-mapping-for-the-selected-orm) only for the selected stack.
- **Stop when:** You can state the storage contract and test the promised round trip, consistency and failure behavior against the actual store. The [state-change example](../examples/state-change-and-publication.md) can help when external publication is part of the promise.

#### Use local AI contracts

- **Start:** Take the [single-area pilot](Authoritative/Canon/Architecture/LocalContracts/adoption-and-automation.md#start-with-a-useful-governed-area). Inspect the actual area and its [coverage and inherited authority](Authoritative/Canon/Architecture/LocalContracts/scope-and-discovery.md#resolve-coverage-and-authority-together), including any exclusions or overlaps.
- **Add when:** For changed public behavior, dependencies or checks, [reconcile the affected sections](Authoritative/Canon/Architecture/LocalContracts/reconciliation-and-authority.md#reconcile-whole-affected-sections). For commands or automation, [check what actually ran and what it proves](Authoritative/Canon/Architecture/LocalContracts/verification-and-trust.md#distinguish-the-evidence-layers); a path match or stamp is not evidence of execution, and a listed command does not grant authority to run it.
- **Stop when:** You can find the rule owner and scope, explain whether the contract needed a change, and identify meaningful runnable checks and their limits. See the [counting subtree example](../examples/local-contract-subtree.md); using this practice does not choose a wider architectural style.

#### Review an assembled change

- **Start:** Inspect the actual delta, callers, local contracts and acceptance criteria. Read [assess the whole intended result](Authoritative/Canon/Planning/assembled-review-and-handoff.md#assess-the-whole-intended-result) and [negative-path evidence](Authoritative/Canon/Verification/scope-and-negative-paths.md).
- **Add when:** If using earlier runs or a moved head, check [evidence freshness](Authoritative/Canon/Verification/evidence-and-freshness.md). If independent review is expected or a finding needs disposition, use [independent review and findings](Authoritative/Canon/Verification/independent-review-and-findings.md). For selected automated gates, inspect [CI evidence and trust](Authoritative/Canon/CI/README.md), not just the reported pass.
- **Stop when:** You can tie actual assembled behavior and failure coverage to the checked revision, identify stale or missing evidence, and return the findings and their disposition. See the [worked review](../examples/review-and-rework.md); author checks, independent review, approval and integration are separate.

#### Plan schema or data evolution

- **Start:** Compare the actual schema, representative data and affected readers/writers. Identify which existing identities and references must survive using [review the semantic delta](Authoritative/Canon/Persistence/schema-evolution.md#review-the-semantic-delta) and [plan compatibility and execution](Authoritative/Canon/Persistence/schema-evolution.md#plan-compatibility-and-execution).
- **Add when:** In a selected [Record Identity](Authoritative/Canon/Persistence/record-identity-standard.md#technical-requirements-in-the-selected-scope) scope, preserve existing UUIDs and foreign references, not new identities for the migrated records. Follow the [bound migration mechanism](Authoritative/Canon/Persistence/schema-evolution.md#follow-the-bound-migration-mechanism); use the [generator-origin rules](Authoritative/Canon/Supplements/Python/orm-and-migrations.md#selectable-generated-revision-origin-policy) only when expressly selected. Review actual generated or written operations either way.
- **Stop when:** The [schema-plan aid](../templates/schema-change-plan.md) can capture compatibility, identity/data retention checks, supported prior states, tested recovery or remaining gaps, and who may authorize execution. A local rehearsal is not deployment or history-reset authority.

#### Organize bounded agent work

- **Start:** Use [a usable assignment](Authoritative/Canon/Planning/task-contracts-and-intake.md#a-usable-assignment) and [contributor authority](Authoritative/Canon/AgenticDevelopment/contributor-authority.md) alongside the actual work, accountable owner and eligible operations.
- **Add when:** For real delegation, read [before delegating](Authoritative/Canon/AgenticDevelopment/delegation-handoff-and-escalation.md#before-delegating) and [usable handoff](Authoritative/Canon/AgenticDevelopment/delegation-handoff-and-escalation.md#make-a-handoff-usable). Follow [operation authority](Authoritative/Canon/RepoManagement/operation-authority.md) for publication or repository mutation. Use [capacity guidance](Authoritative/Canon/AgenticDevelopment/capacity-and-coordination.md) only for real coordination needs and the [runtime supplement](Authoritative/Canon/Supplements/AgentRuntime/README.md) only for an actual selected runtime.
- **Stop when:** Each actor knows the allowed work and operations, expected checks, stop conditions and evidence to return. The [single-contributor example](../examples/single-contributor-workflow.md) shows how to start without creating a team, runtime or workflow engine.

### Bind or assess formal adoption

Start with [binding and scope](Authoritative/Canon/Adoption/binding-and-scope.md), the [active core profile](../profiles/core.md), and the [selection/version decision](Authoritative/Identity/initial-profile-and-version-policy.md). Pin the immutable source revision, trace the ten universal obligations and seven conditional concerns, and record applicable selections, evidence and gaps. Use [Adoption routes](Authoritative/Canon/Adoption/README.md#bind-or-assess-the-core) for conformance, deviations or upgrades. Read the [ontology](Authoritative/Canon/Ontology/Documentation-Ontology.md) before interpreting anything as binding. The collection has no assigned release version.

### Interpret class before acting

| Class | Safe use |
| --- | --- |
| `authoritative` | Binding truth within scope and actual approval. |
| `planning` | Intended work consistent with authority. |
| `reviews` | Findings and evidence. |
| `exploratory` | Investigation and hypotheses. |
| `releases` | Shipment and operational history. |

Lifecycle is separate from class. An active study remains non-binding. Same-class conflicts use supersession and scope; a newer review date is not automatic precedence. The [ontology](Authoritative/Canon/Ontology/Documentation-Ontology.md) supplies complete semantics.

### Lookup and supporting artifacts

Use [catalog.json](../catalog.json) to look up active authoritative documents and templates by ID, title, summary, tags, and path. This is generated navigation, not a profile or additional authority. Repository instructions retain their narrow scopes.

For a topic outside these eight objectives, use the topic indexes below, the [repository operation routes](Authoritative/Canon/RepoManagement/README.md), or the [supplements](Authoritative/Canon/Supplements/README.md) for the technology actually in use.

**Maintaining this guide?** In the full repository, start at `AGENTS.md` and `docs/Planning/maintainer-entry.md` for current assignments and authoring evidence. The [tool instructions](../tools/README.md) give the repository checks. Maintainer planning, source comparisons and research are not supplied in consumer snapshots and do not supply binding authority or prerequisites for using the guide.

## Constraints

Do not treat planned coverage as present. Follow stated applicability and the approved core; additional prescriptions need their governing decision. Keep task routes short and accurate.

## Non-Goals

This navigation does not prescribe a project layout, activate proposals, or make every catalog entry an adopter obligation.

## Related Artifacts

- [Repository purpose](../README.md)
- [Core obligations](Authoritative/Identity/core-profile-obligations.md)
- [Ontology](Authoritative/Canon/Ontology/Documentation-Ontology.md)
- [Checks](../tools/README.md)
- [Architecture navigation](Authoritative/Canon/Architecture/README.md)
- [Domain-modeling navigation](Authoritative/Canon/DomainModeling/README.md)
- [State/persistence navigation](Authoritative/Canon/Persistence/README.md)
- [Identity/authority navigation](Authoritative/Canon/IdentityAndAuthority/README.md)
- [Worked component map](../examples/component-contract-map.md)
- [Agentic-development routes](Authoritative/Canon/AgenticDevelopment/README.md)
- [Grounded planning routes](Authoritative/Canon/Planning/README.md)
