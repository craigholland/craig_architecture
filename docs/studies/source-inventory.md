---
id: craig-architecture-source-inventory
title: "Source inventory and inspection record"
summary: "Records source versions, inspection coverage, comparisons, and access limits for the four-repository architecture study."
doc_class: reviews
template_refs:
  metadata: base_metadata@1.0.0
  content: general_content@1.0.0
status: active
created: 2026-12-02
last_reviewed: 2026-12-02
owners: [craig-holland]
tags: [architecture, provenance, source-inventory, evidence]
related:
  - "./craig-architecture-historical-evolution.md"
  - "./craig-architecture-research-findings.md"
  - "./simba-source-inventory.md"
  - "../../README.md"
supersedes: []
---

# Source inventory and inspection record

## Context

Status: research provenance, not new architectural canon. Inspection date: 2026-12-02, using Craig's supplied project sequence and scope.

## Content

### Inspection method and boundaries

The independent project directory was empty and was not a Git repository. It was initialized locally on `main`; a README and this study area were created. No remote, submodule, package, executable framework, release, or publication was created.

All four supplied `development` tips were resolved with authenticated Git transport (`git ls-remote origin refs/heads/development`). Existing committed objects were read with `git ls-tree`, `git show`, and blob-ID comparison. Local checkout branches were not used as the source version merely because they were checked out. No checkout, reset, fetch, staging, or edit was performed in a reference repository.

Koios's remote tip was absent from its local object database. It was fetched by exact SHA into a separate temporary bare research cache outside all five project repositories. That cache is shallow: no comprehensive Koios path-history claim is made. Its temporary filesystem location is not required to use these documents; permanent source links below identify the original committed sources.

The source sets were recursively enumerated. Architecture, language, planning, AI guidance, local-contract, persistence, and CI model material received close reading and targeted comparisons. Neighboring canon was inspected through its indexes, metadata, purpose/scope, boundaries, key decisions, targeted content, and cross-project changes; catalog/recipe/schema material is inventoried individually below. Example Python tooling was inspected statically, including AST/import-boundary and owner-contract functions, without running source-repository checks or workflows. The MAE organizational PNG was inventoried, not visually assessed. This is a documentation study, not a code-conformance or operational verification audit.

Historical statements, researcher interpretations, and open decisions are separated in the [evolution study](craig-architecture-historical-evolution.md) and [research findings](craig-architecture-research-findings.md). Document metadata is recorded as declared, not recertified. Source-repository authority does not automatically make these study documents or future synthesis authoritative.

### Exact repository versions

The reference URLs reproduce the requested branch locations. Per-file links below use immutable commit SHAs.

| Repository | Requested reference | Inspected branch | Exact inspected commit | Commit timestamp |
| --- | --- | --- | --- | --- |
| Multi-Agent Environment | [docs/Authoritative/Common/Specs](https://github.com/craigholland/multiagent_environment/tree/development/docs/Authoritative/Common/Specs) | remote `development` | [`bb866853b2a05636eaa9a1e35ba72474ff1759ab`](https://github.com/craigholland/multiagent_environment/commit/bb866853b2a05636eaa9a1e35ba72474ff1759ab) | `2026-04-15T11:14:24-07:00` |
| Context Atlas | [docs/Authoritative/Canon](https://github.com/craigholland/context-atlas/tree/development/docs/Authoritative/Canon) | remote `development` | [`8e9b8e41fe60850a6966eb9283bd55993bf4e76f`](https://github.com/craigholland/context-atlas/commit/8e9b8e41fe60850a6966eb9283bd55993bf4e76f) | `2026-04-22T19:21:07Z` |
| Old Coots | [docs/Authoritative/Canon](https://github.com/craigholland/oldcoots/tree/development/docs/Authoritative/Canon) | remote `development` | [`f64f8b75f266e39f1b57bcffd666a99bf7600391`](https://github.com/craigholland/oldcoots/commit/f64f8b75f266e39f1b57bcffd666a99bf7600391) | `2026-05-31T18:41:11-07:00` |
| Koios Cold | [docs/Authoritative/Canon/Architecture](https://github.com/craigholland/koios_cold/tree/development/docs/Authoritative/Canon/Architecture) | remote `development` | [`e186358f0bd3c151e21a25ac0b434a9fa0f1b0e7`](https://github.com/craigholland/koios_cold/commit/e186358f0bd3c151e21a25ac0b434a9fa0f1b0e7) | `2026-11-28T21:33:17Z` |

The commit timestamp identifies the snapshot, not the origin or approval date of each idea. Old Coots's local `development` ref differed from `origin/development`; the live remote SHA above was chosen. Koios's local `development`/`origin/development` refs were behind the live remote. MAE and Context Atlas matched their live remote development tips.

#### Local checkout state at intake

| Repository | Checked-out branch | Local HEAD | Working-tree condition |
| --- | --- | --- | --- |
| Multi-Agent Environment | `development` | `bb866853b2a05636eaa9a1e35ba72474ff1759ab` | 39 porcelain status entries; excluded from the research snapshot |
| Context Atlas | `feature/013-story-5_linux_first_ci_and_contract_command_alignment` | `98763a6e6ce0554bbc6867b157153e4d80397887` | 4 porcelain status entries; excluded from the research snapshot |
| Old Coots | `codex/073b-e2-release-planner-doctrine-plan` | `b2c188778cbee7fceb706b3f2e43a6f9ed380436` | 2 porcelain status entries; excluded from the research snapshot |
| Koios Cold | `codex/development-release-workflow` | `7a9ee691eee80795f0f6f7b31307191ce3a5d5c8` | 16 porcelain status entries; excluded from the research snapshot |

Uncommitted source material was deliberately excluded from historical claims. Reference checkout branches, HEADs, and porcelain status were compared again during closeout. See the verification record below.

### Recursive inventory and document status

Paths in each table are relative to that section's named root. Every entry links to its exact committed location. `authoritative; active` and `APPROVED` are source declarations, not interchangeable status schemas. An index or legacy specification without front matter is identified by its role and placement; no missing approval metadata has been invented. YAML schema identifiers and recipe statuses are not treated as document-level adoption metadata.

| Reference set | Files recursively inventoried | Text files inspected/indexed |
| --- | --- | --- |
| Multi-Agent Environment | 10 | 9 |
| Context Atlas | 99 | 99 |
| Old Coots | 140 | 140 |
| Koios Cold | 6 | 6 |

Total: 255 scoped files, including 254 text artifacts and one organizational image. Additional supporting entry points and bindings are listed separately.

### Multi-Agent Environment: `docs/Authoritative/Common/Specs/`

#### (root)

| Document or artifact | Declared status | Observation |
| --- | --- | --- |
| [README.md](https://github.com/craigholland/multiagent_environment/blob/bb866853b2a05636eaa9a1e35ba72474ff1759ab/docs/Authoritative/Common/Specs/README.md) | No declared document front matter | Source index or MAE-specific supporting specification. |
| [codex_empowered_app_architecture.md](https://github.com/craigholland/multiagent_environment/blob/bb866853b2a05636eaa9a1e35ba72474ff1759ab/docs/Authoritative/Common/Specs/codex_empowered_app_architecture.md) | No declared document front matter | Source index or MAE-specific supporting specification. |
| [craig_architecture.md](https://github.com/craigholland/multiagent_environment/blob/bb866853b2a05636eaa9a1e35ba72474ff1759ab/docs/Authoritative/Common/Specs/craig_architecture.md) | No declared document front matter | Architecture/supplement close reading and comparison. |
| [mae_organizational_model.md](https://github.com/craigholland/multiagent_environment/blob/bb866853b2a05636eaa9a1e35ba72474ff1759ab/docs/Authoritative/Common/Specs/mae_organizational_model.md) | No declared document front matter | Source index or MAE-specific supporting specification. |
| [project_intent.md](https://github.com/craigholland/multiagent_environment/blob/bb866853b2a05636eaa9a1e35ba72474ff1759ab/docs/Authoritative/Common/Specs/project_intent.md) | No declared document front matter | Source index or MAE-specific supporting specification. |
| [repo_topology.md](https://github.com/craigholland/multiagent_environment/blob/bb866853b2a05636eaa9a1e35ba72474ff1759ab/docs/Authoritative/Common/Specs/repo_topology.md) | No declared document front matter | Source index or MAE-specific supporting specification. |
| [shared_layer.md](https://github.com/craigholland/multiagent_environment/blob/bb866853b2a05636eaa9a1e35ba72474ff1759ab/docs/Authoritative/Common/Specs/shared_layer.md) | No declared document front matter | Source index or MAE-specific supporting specification. |
| [target_project_engagement_model.md](https://github.com/craigholland/multiagent_environment/blob/bb866853b2a05636eaa9a1e35ba72474ff1759ab/docs/Authoritative/Common/Specs/target_project_engagement_model.md) | No declared document front matter | Source index or MAE-specific supporting specification. |

#### artifacts

| Document or artifact | Declared status | Observation |
| --- | --- | --- |
| [artifacts/README.md](https://github.com/craigholland/multiagent_environment/blob/bb866853b2a05636eaa9a1e35ba72474ff1759ab/docs/Authoritative/Common/Specs/artifacts/README.md) | No declared document front matter | Source index or MAE-specific supporting specification. |
| [artifacts/mae_organizational_diagram.png](https://github.com/craigholland/multiagent_environment/blob/bb866853b2a05636eaa9a1e35ba72474ff1759ab/docs/Authoritative/Common/Specs/artifacts/mae_organizational_diagram.png) | Binary artifact; no document metadata | Organizational diagram; inventoried, not visually assessed. |

### Context Atlas: `docs/Authoritative/Canon/`

#### (root)

| Document or artifact | Declared status | Observation |
| --- | --- | --- |
| [README.md](https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/README.md) | No declared document front matter | Source index or MAE-specific supporting specification. |

#### AgenticDevelopment

| Document or artifact | Declared status | Observation |
| --- | --- | --- |
| [AgenticDevelopment/Agent-Authority-Model.md](https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/AgenticDevelopment/Agent-Authority-Model.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Agent-Composition-Model.md](https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/AgenticDevelopment/Agent-Composition-Model.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Agentic-Development-Glossary.md](https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/AgenticDevelopment/Agentic-Development-Glossary.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Boundary-Model.md](https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/AgenticDevelopment/Boundary-Model.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Change-Management-Model.md](https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/AgenticDevelopment/Change-Management-Model.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Composition-Decision-Model.md](https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/AgenticDevelopment/Composition-Decision-Model.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Delegation-Model.md](https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/AgenticDevelopment/Delegation-Model.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Discovery-Model.md](https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/AgenticDevelopment/Discovery-Model.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Drift-Model.md](https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/AgenticDevelopment/Drift-Model.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Escalation-Model.md](https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/AgenticDevelopment/Escalation-Model.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Materialization-Boundary-Model.md](https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/AgenticDevelopment/Materialization-Boundary-Model.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Materialization-Traceability-Model.md](https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/AgenticDevelopment/Materialization-Traceability-Model.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Mode-Model.md](https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/AgenticDevelopment/Mode-Model.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Parallel-Decomposition-Model.md](https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/AgenticDevelopment/Parallel-Decomposition-Model.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Platform-Materialization-Model.md](https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/AgenticDevelopment/Platform-Materialization-Model.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Protocols/Delegation-Protocol.md](https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/AgenticDevelopment/Protocols/Delegation-Protocol.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Protocols/Escalation-Protocol.md](https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/AgenticDevelopment/Protocols/Escalation-Protocol.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Protocols/Execution-Slice-Protocol.md](https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/AgenticDevelopment/Protocols/Execution-Slice-Protocol.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Protocols/Handoff-Protocol.md](https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/AgenticDevelopment/Protocols/Handoff-Protocol.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Protocols/Planning-Protocol.md](https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/AgenticDevelopment/Protocols/Planning-Protocol.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Protocols/Protocol-Template.md](https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/AgenticDevelopment/Protocols/Protocol-Template.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Protocols/README.md](https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/AgenticDevelopment/Protocols/README.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Protocols/Recovery-Protocol.md](https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/AgenticDevelopment/Protocols/Recovery-Protocol.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Protocols/Review-Pass-Model.md](https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/AgenticDevelopment/Protocols/Review-Pass-Model.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Protocols/Review-Protocol.md](https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/AgenticDevelopment/Protocols/Review-Protocol.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Protocols/Rework-Protocol.md](https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/AgenticDevelopment/Protocols/Rework-Protocol.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Quick-Mental-Model.md](https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/AgenticDevelopment/Quick-Mental-Model.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/README.md](https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/AgenticDevelopment/README.md) | No declared document front matter | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/RoleArchetypes/README.md](https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/AgenticDevelopment/RoleArchetypes/README.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/RoleArchetypes/backend-staff-engineer.md](https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/AgenticDevelopment/RoleArchetypes/backend-staff-engineer.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/RoleArchetypes/devops-engineer.md](https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/AgenticDevelopment/RoleArchetypes/devops-engineer.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/RoleArchetypes/planning-decomposition-lead.md](https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/AgenticDevelopment/RoleArchetypes/planning-decomposition-lead.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/RoleArchetypes/quality-assurance-engineer.md](https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/AgenticDevelopment/RoleArchetypes/quality-assurance-engineer.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/RoleArchetypes/technical-documentation-writer.md](https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/AgenticDevelopment/RoleArchetypes/technical-documentation-writer.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/RoleArchetypes/user-acceptance-tester.md](https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/AgenticDevelopment/RoleArchetypes/user-acceptance-tester.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Runtime-Capacity-Model.md](https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/AgenticDevelopment/Runtime-Capacity-Model.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Skill-Attachment-Model.md](https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/AgenticDevelopment/Skill-Attachment-Model.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Skill-Contract.md](https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/AgenticDevelopment/Skill-Contract.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Skills/README.md](https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/AgenticDevelopment/Skills/README.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Skills/backend-architecture-clean.md](https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/AgenticDevelopment/Skills/backend-architecture-clean.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Skills/backend-architecture-solid.md](https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/AgenticDevelopment/Skills/backend-architecture-solid.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Skills/change-management.md](https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/AgenticDevelopment/Skills/change-management.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Skills/ci-cd-pipeline-operations.md](https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/AgenticDevelopment/Skills/ci-cd-pipeline-operations.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Skills/composition-and-integration-planning.md](https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/AgenticDevelopment/Skills/composition-and-integration-planning.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Skills/git-branch-and-history.md](https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/AgenticDevelopment/Skills/git-branch-and-history.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Skills/github-pr-review-and-handoff.md](https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/AgenticDevelopment/Skills/github-pr-review-and-handoff.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Skills/operational-delivery-readiness.md](https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/AgenticDevelopment/Skills/operational-delivery-readiness.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Skills/planning-decomposition.md](https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/AgenticDevelopment/Skills/planning-decomposition.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Skills/python-authoring.md](https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/AgenticDevelopment/Skills/python-authoring.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Skills/python-debugging.md](https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/AgenticDevelopment/Skills/python-debugging.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Skills/python-testing.md](https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/AgenticDevelopment/Skills/python-testing.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Skills/recovery-triage.md](https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/AgenticDevelopment/Skills/recovery-triage.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Skills/review-findings-analysis.md](https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/AgenticDevelopment/Skills/review-findings-analysis.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Skills/rework-remediation.md](https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/AgenticDevelopment/Skills/rework-remediation.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/SpecialistArchetypes/README.md](https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/AgenticDevelopment/SpecialistArchetypes/README.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/SpecialistArchetypes/delivery-and-recovery-specialist.md](https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/AgenticDevelopment/SpecialistArchetypes/delivery-and-recovery-specialist.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/SpecialistArchetypes/planning-and-change-specialist.md](https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/AgenticDevelopment/SpecialistArchetypes/planning-and-change-specialist.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/SpecialistArchetypes/python-implementation-specialist.md](https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/AgenticDevelopment/SpecialistArchetypes/python-implementation-specialist.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/SpecialistArchetypes/review-and-readiness-specialist.md](https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/AgenticDevelopment/SpecialistArchetypes/review-and-readiness-specialist.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Template-Model.md](https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/AgenticDevelopment/Template-Model.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Templates/README.md](https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/AgenticDevelopment/Templates/README.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Validation-Model.md](https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/AgenticDevelopment/Validation-Model.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/__ai__.md](https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/AgenticDevelopment/__ai__.md) | No declared document front matter | Agentic model, protocol/workflow, catalog, or local guidance. |

#### Architecture

| Document or artifact | Declared status | Observation |
| --- | --- | --- |
| [Architecture/Craig-Architecture-AI-Guidance.md](https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/Architecture/Craig-Architecture-AI-Guidance.md) | authoritative; active | Architecture/supplement close reading and comparison. |
| [Architecture/Craig-Architecture-Planning-And-Decomposition.md](https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/Architecture/Craig-Architecture-Planning-And-Decomposition.md) | authoritative; active | Architecture/supplement close reading and comparison. |
| [Architecture/Craig-Architecture-Python.md](https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/Architecture/Craig-Architecture-Python.md) | authoritative; active | Architecture/supplement close reading and comparison. |
| [Architecture/Craig-Architecture-__ai__-Template.md](https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/Architecture/Craig-Architecture-__ai__-Template.md) | authoritative; active | Architecture/supplement close reading and comparison. |
| [Architecture/Craig-Architecture.md](https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/Architecture/Craig-Architecture.md) | authoritative; active | Architecture/supplement close reading and comparison. |
| [Architecture/README.md](https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/Architecture/README.md) | No declared document front matter | Architecture/supplement close reading and comparison. |
| [Architecture/example_ci_scripts/README.md](https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/Architecture/example_ci_scripts/README.md) | authoritative; active | Reference enforcement example; inspected statically, not executed. |
| [Architecture/example_ci_scripts/github_workflows/ai-last-verified.example.yml](https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/Architecture/example_ci_scripts/github_workflows/ai-last-verified.example.yml) | No declared document front matter | Reference enforcement example; inspected statically, not executed. |
| [Architecture/example_ci_scripts/github_workflows/ai-verify-folder-contracts.example.yml](https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/Architecture/example_ci_scripts/github_workflows/ai-verify-folder-contracts.example.yml) | No declared document front matter | Reference enforcement example; inspected statically, not executed. |
| [Architecture/example_ci_scripts/github_workflows/ci.example.yml](https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/Architecture/example_ci_scripts/github_workflows/ci.example.yml) | No declared document front matter | Reference enforcement example; inspected statically, not executed. |
| [Architecture/example_ci_scripts/python/ai_verify_contracts.py](https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/Architecture/example_ci_scripts/python/ai_verify_contracts.py) | No declared document front matter | Reference enforcement example; inspected statically, not executed. |
| [Architecture/example_ci_scripts/python/check_ai_docs.py](https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/Architecture/example_ci_scripts/python/check_ai_docs.py) | No declared document front matter | Reference enforcement example; inspected statically, not executed. |
| [Architecture/example_ci_scripts/python/check_import_boundaries.py](https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/Architecture/example_ci_scripts/python/check_import_boundaries.py) | No declared document front matter | Reference enforcement example; inspected statically, not executed. |
| [Architecture/example_ci_scripts/python/import_boundary_rules.example.toml](https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/Architecture/example_ci_scripts/python/import_boundary_rules.example.toml) | No declared document front matter | Reference enforcement example; inspected statically, not executed. |
| [Architecture/example_ci_scripts/python/update_last_verified.py](https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/Architecture/example_ci_scripts/python/update_last_verified.py) | No declared document front matter | Reference enforcement example; inspected statically, not executed. |
| [Architecture/example_ci_scripts/python/validate_ai_docs.py](https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/Architecture/example_ci_scripts/python/validate_ai_docs.py) | No declared document front matter | Reference enforcement example; inspected statically, not executed. |

#### Ontology

| Document or artifact | Declared status | Observation |
| --- | --- | --- |
| [Ontology/Documentation-Ontology.md](https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/Ontology/Documentation-Ontology.md) | authoritative; active | Document trust/class or versioned authoring-template guidance. |
| [Ontology/README.md](https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/Ontology/README.md) | No declared document front matter | Document trust/class or versioned authoring-template guidance. |
| [Ontology/authoritative_content.md](https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/Ontology/authoritative_content.md) | active | Document trust/class or versioned authoring-template guidance. |
| [Ontology/base_metadata.md](https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/Ontology/base_metadata.md) | active | Document trust/class or versioned authoring-template guidance. |
| [Ontology/general_content.md](https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/Ontology/general_content.md) | active | Document trust/class or versioned authoring-template guidance. |
| [Ontology/planning_content.md](https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/Ontology/planning_content.md) | active | Document trust/class or versioned authoring-template guidance. |

#### RepoManagement

| Document or artifact | Declared status | Observation |
| --- | --- | --- |
| [RepoManagement/Audit-Identity-Model.md](https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/RepoManagement/Audit-Identity-Model.md) | authoritative; active | Repository governance or provider-specific supplement. |
| [RepoManagement/Authorization-Model.md](https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/RepoManagement/Authorization-Model.md) | authoritative; active | Repository governance or provider-specific supplement. |
| [RepoManagement/Branch-Target-Policy-Model.md](https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/RepoManagement/Branch-Target-Policy-Model.md) | authoritative; active | Repository governance or provider-specific supplement. |
| [RepoManagement/GitHub/Audit-Identity-Guidance.md](https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/RepoManagement/GitHub/Audit-Identity-Guidance.md) | authoritative; active | Repository governance or provider-specific supplement. |
| [RepoManagement/GitHub/Branch-Protection-Model.md](https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/RepoManagement/GitHub/Branch-Protection-Model.md) | authoritative; active | Repository governance or provider-specific supplement. |
| [RepoManagement/GitHub/GitHub-App-Model.md](https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/RepoManagement/GitHub/GitHub-App-Model.md) | authoritative; active | Repository governance or provider-specific supplement. |
| [RepoManagement/GitHub/Pull-Request-Operation-Model.md](https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/RepoManagement/GitHub/Pull-Request-Operation-Model.md) | authoritative; active | Repository governance or provider-specific supplement. |
| [RepoManagement/GitHub/README.md](https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/RepoManagement/GitHub/README.md) | authoritative; active | Repository governance or provider-specific supplement. |
| [RepoManagement/Operation-Model.md](https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/RepoManagement/Operation-Model.md) | authoritative; active | Repository governance or provider-specific supplement. |
| [RepoManagement/Principal-Model.md](https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/RepoManagement/Principal-Model.md) | authoritative; active | Repository governance or provider-specific supplement. |
| [RepoManagement/README.md](https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/RepoManagement/README.md) | authoritative; active | Repository governance or provider-specific supplement. |
| [RepoManagement/RepoManagement-Glossary.md](https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/RepoManagement/RepoManagement-Glossary.md) | authoritative; active | Repository governance or provider-specific supplement. |
| [RepoManagement/__ai__.md](https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/RepoManagement/__ai__.md) | No declared document front matter | Repository governance or provider-specific supplement. |

### Old Coots: `docs/Authoritative/Canon/`

#### (root)

| Document or artifact | Declared status | Observation |
| --- | --- | --- |
| [README.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/README.md) | No declared document front matter | Source index or MAE-specific supporting specification. |

#### AgenticDevelopment

| Document or artifact | Declared status | Observation |
| --- | --- | --- |
| [AgenticDevelopment/Agent-Authority-Model.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/AgenticDevelopment/Agent-Authority-Model.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Agent-Composition-Model.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/AgenticDevelopment/Agent-Composition-Model.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Agentic-Development-Glossary.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/AgenticDevelopment/Agentic-Development-Glossary.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Authority/QA-Coordinator-Authority-Matrix.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/AgenticDevelopment/Authority/QA-Coordinator-Authority-Matrix.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Authority/README.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/AgenticDevelopment/Authority/README.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Boundary-Model.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/AgenticDevelopment/Boundary-Model.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Change-Management-Model.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/AgenticDevelopment/Change-Management-Model.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Composition-Decision-Model.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/AgenticDevelopment/Composition-Decision-Model.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Delegation-Model.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/AgenticDevelopment/Delegation-Model.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Discovery-Model.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/AgenticDevelopment/Discovery-Model.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Drift-Model.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/AgenticDevelopment/Drift-Model.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Escalation-Model.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/AgenticDevelopment/Escalation-Model.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Materialization-Boundary-Model.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/AgenticDevelopment/Materialization-Boundary-Model.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Materialization-Traceability-Model.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/AgenticDevelopment/Materialization-Traceability-Model.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Mode-Model.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/AgenticDevelopment/Mode-Model.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Parallel-Decomposition-Model.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/AgenticDevelopment/Parallel-Decomposition-Model.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Platform-Materialization-Model.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/AgenticDevelopment/Platform-Materialization-Model.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/QA-Evidence-Model.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/AgenticDevelopment/QA-Evidence-Model.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/QA-Evidence-Schema.yaml](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/AgenticDevelopment/QA-Evidence-Schema.yaml) | No declared document front matter | Schema, template, or workflow recipe; supporting artifact, not evidence of execution. |
| [AgenticDevelopment/QA-Finalization-Schema.yaml](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/AgenticDevelopment/QA-Finalization-Schema.yaml) | No declared document front matter | Schema, template, or workflow recipe; supporting artifact, not evidence of execution. |
| [AgenticDevelopment/Quick-Mental-Model.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/AgenticDevelopment/Quick-Mental-Model.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/README.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/AgenticDevelopment/README.md) | No declared document front matter | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/RoleArchetypes/README.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/AgenticDevelopment/RoleArchetypes/README.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/RoleArchetypes/backend-staff-engineer.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/AgenticDevelopment/RoleArchetypes/backend-staff-engineer.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/RoleArchetypes/devops-engineer.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/AgenticDevelopment/RoleArchetypes/devops-engineer.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/RoleArchetypes/frontend-product-experience-engineer.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/AgenticDevelopment/RoleArchetypes/frontend-product-experience-engineer.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/RoleArchetypes/planning-decomposition-lead.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/AgenticDevelopment/RoleArchetypes/planning-decomposition-lead.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/RoleArchetypes/quality-assurance-engineer.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/AgenticDevelopment/RoleArchetypes/quality-assurance-engineer.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/RoleArchetypes/technical-documentation-writer.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/AgenticDevelopment/RoleArchetypes/technical-documentation-writer.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/RoleArchetypes/user-acceptance-tester.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/AgenticDevelopment/RoleArchetypes/user-acceptance-tester.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Runtime-Capacity-Model.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/AgenticDevelopment/Runtime-Capacity-Model.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Skill-Attachment-Model.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/AgenticDevelopment/Skill-Attachment-Model.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Skill-Contract.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/AgenticDevelopment/Skill-Contract.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Skills/README.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/AgenticDevelopment/Skills/README.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Skills/backend-architecture-clean.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/AgenticDevelopment/Skills/backend-architecture-clean.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Skills/backend-architecture-solid.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/AgenticDevelopment/Skills/backend-architecture-solid.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Skills/browser-visual-ux-qa.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/AgenticDevelopment/Skills/browser-visual-ux-qa.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Skills/change-management.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/AgenticDevelopment/Skills/change-management.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Skills/ci-cd-pipeline-operations.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/AgenticDevelopment/Skills/ci-cd-pipeline-operations.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Skills/ci-evidence-execution.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/AgenticDevelopment/Skills/ci-evidence-execution.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Skills/composition-and-integration-planning.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/AgenticDevelopment/Skills/composition-and-integration-planning.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Skills/css-responsive-interface-design.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/AgenticDevelopment/Skills/css-responsive-interface-design.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Skills/engineering-architecture-decomposition.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/AgenticDevelopment/Skills/engineering-architecture-decomposition.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Skills/git-branch-and-history.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/AgenticDevelopment/Skills/git-branch-and-history.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Skills/github-pr-review-and-handoff.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/AgenticDevelopment/Skills/github-pr-review-and-handoff.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Skills/operational-delivery-readiness.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/AgenticDevelopment/Skills/operational-delivery-readiness.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Skills/planning-decomposition.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/AgenticDevelopment/Skills/planning-decomposition.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Skills/python-authoring.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/AgenticDevelopment/Skills/python-authoring.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Skills/python-debugging.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/AgenticDevelopment/Skills/python-debugging.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Skills/python-testing.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/AgenticDevelopment/Skills/python-testing.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Skills/react-ui-authoring.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/AgenticDevelopment/Skills/react-ui-authoring.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Skills/recovery-triage.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/AgenticDevelopment/Skills/recovery-triage.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Skills/review-findings-analysis.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/AgenticDevelopment/Skills/review-findings-analysis.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Skills/rework-remediation.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/AgenticDevelopment/Skills/rework-remediation.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Skills/tailwind-utility-styling.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/AgenticDevelopment/Skills/tailwind-utility-styling.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Skills/tauri-desktop-shell-integration.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/AgenticDevelopment/Skills/tauri-desktop-shell-integration.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Skills/typescript-frontend-engineering.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/AgenticDevelopment/Skills/typescript-frontend-engineering.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Skills/vite-frontend-tooling.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/AgenticDevelopment/Skills/vite-frontend-tooling.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/SpecialistArchetypes/README.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/AgenticDevelopment/SpecialistArchetypes/README.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/SpecialistArchetypes/delivery-and-recovery-specialist.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/AgenticDevelopment/SpecialistArchetypes/delivery-and-recovery-specialist.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/SpecialistArchetypes/frontend-implementation-specialist.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/AgenticDevelopment/SpecialistArchetypes/frontend-implementation-specialist.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/SpecialistArchetypes/planning-and-change-specialist.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/AgenticDevelopment/SpecialistArchetypes/planning-and-change-specialist.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/SpecialistArchetypes/python-implementation-specialist.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/AgenticDevelopment/SpecialistArchetypes/python-implementation-specialist.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/SpecialistArchetypes/review-and-readiness-specialist.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/AgenticDevelopment/SpecialistArchetypes/review-and-readiness-specialist.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/SpecialistArchetypes/visual-ux-review-specialist.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/AgenticDevelopment/SpecialistArchetypes/visual-ux-review-specialist.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Template-Model.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/AgenticDevelopment/Template-Model.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Templates/README.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/AgenticDevelopment/Templates/README.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Templates/Task-QA-Review-Template.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/AgenticDevelopment/Templates/Task-QA-Review-Template.md) | authoritative; template | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Validation-Model.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/AgenticDevelopment/Validation-Model.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Workflows/Protocols/Delegation-Protocol.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/AgenticDevelopment/Workflows/Protocols/Delegation-Protocol.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Workflows/Protocols/Escalation-Protocol.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/AgenticDevelopment/Workflows/Protocols/Escalation-Protocol.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Workflows/Protocols/Execution-Slice-Protocol.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/AgenticDevelopment/Workflows/Protocols/Execution-Slice-Protocol.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Workflows/Protocols/Handoff-Protocol.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/AgenticDevelopment/Workflows/Protocols/Handoff-Protocol.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Workflows/Protocols/Planning-Protocol.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/AgenticDevelopment/Workflows/Protocols/Planning-Protocol.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Workflows/Protocols/Protocol-Template.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/AgenticDevelopment/Workflows/Protocols/Protocol-Template.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Workflows/Protocols/README.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/AgenticDevelopment/Workflows/Protocols/README.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Workflows/Protocols/Recovery-Protocol.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/AgenticDevelopment/Workflows/Protocols/Recovery-Protocol.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Workflows/Protocols/Review-Pass-Model.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/AgenticDevelopment/Workflows/Protocols/Review-Pass-Model.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Workflows/Protocols/Review-Protocol.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/AgenticDevelopment/Workflows/Protocols/Review-Protocol.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Workflows/Protocols/Rework-Protocol.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/AgenticDevelopment/Workflows/Protocols/Rework-Protocol.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Workflows/README.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/AgenticDevelopment/Workflows/README.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Workflows/Recipes/README.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/AgenticDevelopment/Workflows/Recipes/README.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Workflows/Recipes/backend-task-sliced-implementation.yaml](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/AgenticDevelopment/Workflows/Recipes/backend-task-sliced-implementation.yaml) | No declared document front matter | Schema, template, or workflow recipe; supporting artifact, not evidence of execution. |
| [AgenticDevelopment/Workflows/Recipes/coordinator-gate-verification.yaml](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/AgenticDevelopment/Workflows/Recipes/coordinator-gate-verification.yaml) | No declared document front matter | Schema, template, or workflow recipe; supporting artifact, not evidence of execution. |
| [AgenticDevelopment/Workflows/Recipes/qa-architecture-review-story.yaml](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/AgenticDevelopment/Workflows/Recipes/qa-architecture-review-story.yaml) | No declared document front matter | Schema, template, or workflow recipe; supporting artifact, not evidence of execution. |
| [AgenticDevelopment/Workflows/Recipes/qa-code-review-task-pr.yaml](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/AgenticDevelopment/Workflows/Recipes/qa-code-review-task-pr.yaml) | No declared document front matter | Schema, template, or workflow recipe; supporting artifact, not evidence of execution. |
| [AgenticDevelopment/Workflows/Recipes/qa-product-review-epic.yaml](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/AgenticDevelopment/Workflows/Recipes/qa-product-review-epic.yaml) | No declared document front matter | Schema, template, or workflow recipe; supporting artifact, not evidence of execution. |
| [AgenticDevelopment/Workflows/Recipes/qa-release-readiness-review-release.yaml](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/AgenticDevelopment/Workflows/Recipes/qa-release-readiness-review-release.yaml) | No declared document front matter | Schema, template, or workflow recipe; supporting artifact, not evidence of execution. |
| [AgenticDevelopment/Workflows/Recipes/qa-security-review-story.yaml](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/AgenticDevelopment/Workflows/Recipes/qa-security-review-story.yaml) | No declared document front matter | Schema, template, or workflow recipe; supporting artifact, not evidence of execution. |
| [AgenticDevelopment/Workflows/Recipes/release-planning-decomposition.yaml](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/AgenticDevelopment/Workflows/Recipes/release-planning-decomposition.yaml) | No declared document front matter | Schema, template, or workflow recipe; supporting artifact, not evidence of execution. |
| [AgenticDevelopment/Workflows/Recipes/worker-task-sliced-implementation.yaml](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/AgenticDevelopment/Workflows/Recipes/worker-task-sliced-implementation.yaml) | No declared document front matter | Schema, template, or workflow recipe; supporting artifact, not evidence of execution. |
| [AgenticDevelopment/Workflows/Workflow-Model.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/AgenticDevelopment/Workflows/Workflow-Model.md) | authoritative; active | Agentic model, protocol/workflow, catalog, or local guidance. |
| [AgenticDevelopment/Workflows/workflow.schema.yaml](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/AgenticDevelopment/Workflows/workflow.schema.yaml) | No declared document front matter | Schema, template, or workflow recipe; supporting artifact, not evidence of execution. |
| [AgenticDevelopment/__ai__.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/AgenticDevelopment/__ai__.md) | No declared document front matter | Agentic model, protocol/workflow, catalog, or local guidance. |

#### Architecture

| Document or artifact | Declared status | Observation |
| --- | --- | --- |
| [Architecture/Craig-Architecture-AI-Guidance.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/Architecture/Craig-Architecture-AI-Guidance.md) | authoritative; active | Architecture/supplement close reading and comparison. |
| [Architecture/Craig-Architecture-Persistence-And-Migrations.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/Architecture/Craig-Architecture-Persistence-And-Migrations.md) | authoritative; active | Architecture/supplement close reading and comparison. |
| [Architecture/Craig-Architecture-Planning-And-Decomposition.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/Architecture/Craig-Architecture-Planning-And-Decomposition.md) | authoritative; active | Architecture/supplement close reading and comparison. |
| [Architecture/Craig-Architecture-Python.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/Architecture/Craig-Architecture-Python.md) | authoritative; active | Architecture/supplement close reading and comparison. |
| [Architecture/Craig-Architecture-__ai__-Template.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/Architecture/Craig-Architecture-__ai__-Template.md) | authoritative; active | Architecture/supplement close reading and comparison. |
| [Architecture/Craig-Architecture.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/Architecture/Craig-Architecture.md) | authoritative; active | Architecture/supplement close reading and comparison. |
| [Architecture/README.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/Architecture/README.md) | No declared document front matter | Architecture/supplement close reading and comparison. |
| [Architecture/example_ci_scripts/README.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/Architecture/example_ci_scripts/README.md) | authoritative; active | Reference enforcement example; inspected statically, not executed. |
| [Architecture/example_ci_scripts/github_workflows/ai-last-verified.example.yml](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/Architecture/example_ci_scripts/github_workflows/ai-last-verified.example.yml) | No declared document front matter | Reference enforcement example; inspected statically, not executed. |
| [Architecture/example_ci_scripts/github_workflows/ai-verify-folder-contracts.example.yml](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/Architecture/example_ci_scripts/github_workflows/ai-verify-folder-contracts.example.yml) | No declared document front matter | Reference enforcement example; inspected statically, not executed. |
| [Architecture/example_ci_scripts/github_workflows/ci.example.yml](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/Architecture/example_ci_scripts/github_workflows/ci.example.yml) | No declared document front matter | Reference enforcement example; inspected statically, not executed. |
| [Architecture/example_ci_scripts/python/ai_verify_contracts.py](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/Architecture/example_ci_scripts/python/ai_verify_contracts.py) | No declared document front matter | Reference enforcement example; inspected statically, not executed. |
| [Architecture/example_ci_scripts/python/check_ai_docs.py](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/Architecture/example_ci_scripts/python/check_ai_docs.py) | No declared document front matter | Reference enforcement example; inspected statically, not executed. |
| [Architecture/example_ci_scripts/python/check_import_boundaries.py](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/Architecture/example_ci_scripts/python/check_import_boundaries.py) | No declared document front matter | Reference enforcement example; inspected statically, not executed. |
| [Architecture/example_ci_scripts/python/import_boundary_rules.example.toml](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/Architecture/example_ci_scripts/python/import_boundary_rules.example.toml) | No declared document front matter | Reference enforcement example; inspected statically, not executed. |
| [Architecture/example_ci_scripts/python/update_last_verified.py](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/Architecture/example_ci_scripts/python/update_last_verified.py) | No declared document front matter | Reference enforcement example; inspected statically, not executed. |
| [Architecture/example_ci_scripts/python/validate_ai_docs.py](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/Architecture/example_ci_scripts/python/validate_ai_docs.py) | No declared document front matter | Reference enforcement example; inspected statically, not executed. |

#### CI

| Document or artifact | Declared status | Observation |
| --- | --- | --- |
| [CI/CI-Agent-Execution-Model.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/CI/CI-Agent-Execution-Model.md) | authoritative; active | CI evidence/check/execution standard or supporting template. |
| [CI/CI-Check-Level-Model.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/CI/CI-Check-Level-Model.md) | authoritative; active | CI evidence/check/execution standard or supporting template. |
| [CI/CI-Check-Manifest-Template.yaml](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/CI/CI-Check-Manifest-Template.yaml) | No declared document front matter | Schema, template, or workflow recipe; supporting artifact, not evidence of execution. |
| [CI/CI-Evidence-Model.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/CI/CI-Evidence-Model.md) | authoritative; active | CI evidence/check/execution standard or supporting template. |
| [CI/CI-Evidence-Schema.yaml](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/CI/CI-Evidence-Schema.yaml) | No declared document front matter | Schema, template, or workflow recipe; supporting artifact, not evidence of execution. |
| [CI/CI-Evidence-Template.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/CI/CI-Evidence-Template.md) | authoritative; template | CI evidence/check/execution standard or supporting template. |
| [CI/CI-Finalization-Schema.yaml](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/CI/CI-Finalization-Schema.yaml) | No declared document front matter | Schema, template, or workflow recipe; supporting artifact, not evidence of execution. |
| [CI/README.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/CI/README.md) | authoritative; active | CI evidence/check/execution standard or supporting template. |
| [CI/__ai__.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/CI/__ai__.md) | No declared document front matter | CI evidence/check/execution standard or supporting template. |

#### Ontology

| Document or artifact | Declared status | Observation |
| --- | --- | --- |
| [Ontology/Documentation-Ontology.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/Ontology/Documentation-Ontology.md) | authoritative; active | Document trust/class or versioned authoring-template guidance. |
| [Ontology/README.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/Ontology/README.md) | No declared document front matter | Document trust/class or versioned authoring-template guidance. |
| [Ontology/authoritative_content.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/Ontology/authoritative_content.md) | active | Document trust/class or versioned authoring-template guidance. |
| [Ontology/base_metadata.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/Ontology/base_metadata.md) | active | Document trust/class or versioned authoring-template guidance. |
| [Ontology/general_content.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/Ontology/general_content.md) | active | Document trust/class or versioned authoring-template guidance. |
| [Ontology/planning_content.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/Ontology/planning_content.md) | active | Document trust/class or versioned authoring-template guidance. |

#### RepoManagement

| Document or artifact | Declared status | Observation |
| --- | --- | --- |
| [RepoManagement/Audit-Identity-Model.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/RepoManagement/Audit-Identity-Model.md) | authoritative; active | Repository governance or provider-specific supplement. |
| [RepoManagement/Authorization-Model.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/RepoManagement/Authorization-Model.md) | authoritative; active | Repository governance or provider-specific supplement. |
| [RepoManagement/Branch-Target-Policy-Model.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/RepoManagement/Branch-Target-Policy-Model.md) | authoritative; active | Repository governance or provider-specific supplement. |
| [RepoManagement/GitHub/Audit-Identity-Guidance.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/RepoManagement/GitHub/Audit-Identity-Guidance.md) | authoritative; active | Repository governance or provider-specific supplement. |
| [RepoManagement/GitHub/Branch-Protection-Model.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/RepoManagement/GitHub/Branch-Protection-Model.md) | authoritative; active | Repository governance or provider-specific supplement. |
| [RepoManagement/GitHub/GitHub-App-Model.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/RepoManagement/GitHub/GitHub-App-Model.md) | authoritative; active | Repository governance or provider-specific supplement. |
| [RepoManagement/GitHub/Pull-Request-Operation-Model.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/RepoManagement/GitHub/Pull-Request-Operation-Model.md) | authoritative; active | Repository governance or provider-specific supplement. |
| [RepoManagement/GitHub/README.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/RepoManagement/GitHub/README.md) | authoritative; active | Repository governance or provider-specific supplement. |
| [RepoManagement/Operation-Model.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/RepoManagement/Operation-Model.md) | authoritative; active | Repository governance or provider-specific supplement. |
| [RepoManagement/Principal-Model.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/RepoManagement/Principal-Model.md) | authoritative; active | Repository governance or provider-specific supplement. |
| [RepoManagement/README.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/RepoManagement/README.md) | authoritative; active | Repository governance or provider-specific supplement. |
| [RepoManagement/RepoManagement-Glossary.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/RepoManagement/RepoManagement-Glossary.md) | authoritative; active | Repository governance or provider-specific supplement. |
| [RepoManagement/__ai__.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Canon/RepoManagement/__ai__.md) | No declared document front matter | Repository governance or provider-specific supplement. |

### Koios Cold: `docs/Authoritative/Canon/Architecture/`

#### (root)

| Document or artifact | Declared status | Observation |
| --- | --- | --- |
| [Craig-Architecture-Planning-And-Decomposition.md](https://github.com/craigholland/koios_cold/blob/e186358f0bd3c151e21a25ac0b434a9fa0f1b0e7/docs/Authoritative/Canon/Architecture/Craig-Architecture-Planning-And-Decomposition.md) | APPROVED | Architecture/supplement close reading and comparison. |
| [Craig-Architecture-Python.md](https://github.com/craigholland/koios_cold/blob/e186358f0bd3c151e21a25ac0b434a9fa0f1b0e7/docs/Authoritative/Canon/Architecture/Craig-Architecture-Python.md) | APPROVED | Architecture/supplement close reading and comparison. |
| [Craig-Architecture-__ai__-Template.md](https://github.com/craigholland/koios_cold/blob/e186358f0bd3c151e21a25ac0b434a9fa0f1b0e7/docs/Authoritative/Canon/Architecture/Craig-Architecture-__ai__-Template.md) | APPROVED | Architecture/supplement close reading and comparison. |
| [Craig-Architecture.md](https://github.com/craigholland/koios_cold/blob/e186358f0bd3c151e21a25ac0b434a9fa0f1b0e7/docs/Authoritative/Canon/Architecture/Craig-Architecture.md) | APPROVED | Architecture/supplement close reading and comparison. |
| [README.md](https://github.com/craigholland/koios_cold/blob/e186358f0bd3c151e21a25ac0b434a9fa0f1b0e7/docs/Authoritative/Canon/Architecture/README.md) | APPROVED | Architecture/supplement close reading and comparison. |

#### AI_Guidance

| Document or artifact | Declared status | Observation |
| --- | --- | --- |
| [AI_Guidance/Craig-Architecture-AI-Guidance.md](https://github.com/craigholland/koios_cold/blob/e186358f0bd3c151e21a25ac0b434a9fa0f1b0e7/docs/Authoritative/Canon/Architecture/AI_Guidance/Craig-Architecture-AI-Guidance.md) | APPROVED | Architecture/supplement close reading and comparison. |

### Additional supporting sources and relationships

These sources clarify adoption, authority, and project binding. They were read at the same SHA as their repository's reference set. They are not promoted into universal architectural requirements.

| Repository | Supporting source | Role |
| --- | --- | --- |
| Multi-Agent Environment | [AGENTS.md](https://github.com/craigholland/multiagent_environment/blob/bb866853b2a05636eaa9a1e35ba72474ff1759ab/AGENTS.md) | Entry-point authority/read order; distinguishes MAE runtime from target-project authority. Source status: No declared document front matter. |
| Multi-Agent Environment | [docs/Authoritative/README.md](https://github.com/craigholland/multiagent_environment/blob/bb866853b2a05636eaa9a1e35ba72474ff1759ab/docs/Authoritative/README.md) | Authoritative source navigation. Source status: No declared document front matter. |
| Context Atlas | [docs/Authoritative/Canon/README.md](https://github.com/craigholland/context-atlas/blob/8e9b8e41fe60850a6966eb9283bd55993bf4e76f/docs/Authoritative/Canon/README.md) | Portable canon versus Identity/planning; neighboring discipline index. Source status: No declared document front matter. |
| Old Coots | [docs/Authoritative/README.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/README.md) | Source-of-truth navigation. Source status: No declared document front matter. |
| Old Coots | [docs/Authoritative/Identity/README.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Identity/README.md) | Project application and integration bindings. Source status: No declared document front matter. |
| Old Coots | [docs/Authoritative/Identity/AgenticDevelopment/Bindings/Workflows/Release-Planner-Workflow.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Identity/AgenticDevelopment/Bindings/Workflows/Release-Planner-Workflow.md) | Concrete planning workflow binding; distinguished from portable recipes. Source status: authoritative; active. |
| Old Coots | [docs/Authoritative/Identity/AgenticDevelopment/Bindings/Workflows/Worker-Task-Sliced-Implementation-Workflow.md](https://github.com/craigholland/oldcoots/blob/f64f8b75f266e39f1b57bcffd666a99bf7600391/docs/Authoritative/Identity/AgenticDevelopment/Bindings/Workflows/Worker-Task-Sliced-Implementation-Workflow.md) | Concrete implementation/handoff policy stays downstream. Source status: authoritative; active. |
| Koios Cold | [AGENTS.md](https://github.com/craigholland/koios_cold/blob/e186358f0bd3c151e21a25ac0b434a9fa0f1b0e7/AGENTS.md) | Contributor entry point; scoped authorization and read order. Source status: APPROVED. |
| Koios Cold | [docs/README.md](https://github.com/craigholland/koios_cold/blob/e186358f0bd3c151e21a25ac0b434a9fa0f1b0e7/docs/README.md) | Development handbook entry point. Source status: APPROVED. |
| Koios Cold | [docs/Authoritative/README.md](https://github.com/craigholland/koios_cold/blob/e186358f0bd3c151e21a25ac0b434a9fa0f1b0e7/docs/Authoritative/README.md) | Authority and navigation. Source status: APPROVED. |
| Koios Cold | [docs/Authoritative/Canon/README.md](https://github.com/craigholland/koios_cold/blob/e186358f0bd3c151e21a25ac0b434a9fa0f1b0e7/docs/Authoritative/Canon/README.md) | Portable canon versus project choices. Source status: APPROVED. |
| Koios Cold | [docs/Authoritative/Identity/README.md](https://github.com/craigholland/koios_cold/blob/e186358f0bd3c151e21a25ac0b434a9fa0f1b0e7/docs/Authoritative/Identity/README.md) | Project binding index. Source status: APPROVED. |
| Koios Cold | [docs/Authoritative/Identity/development_profile.md](https://github.com/craigholland/koios_cold/blob/e186358f0bd3c151e21a25ac0b434a9fa0f1b0e7/docs/Authoritative/Identity/development_profile.md) | Python semantic state/Godot presentation; design-source availability. Source status: APPROVED. |
| Koios Cold | [docs/Authoritative/Identity/agent_workflow.md](https://github.com/craigholland/koios_cold/blob/e186358f0bd3c151e21a25ac0b434a9fa0f1b0e7/docs/Authoritative/Identity/agent_workflow.md) | Project branch/promotion practices; not universal architecture. Source status: APPROVED. |
| Koios Cold | [docs/Authoritative/Identity/verification_contract.md](https://github.com/craigholland/koios_cold/blob/e186358f0bd3c151e21a25ac0b434a9fa0f1b0e7/docs/Authoritative/Identity/verification_contract.md) | Actual configured project verification; not claimed to have run here. Source status: APPROVED. |
| Koios Cold | [docs/Authoritative/Identity/source_organization.md](https://github.com/craigholland/koios_cold/blob/e186358f0bd3c151e21a25ac0b434a9fa0f1b0e7/docs/Authoritative/Identity/source_organization.md) | Project-specific ownership homes; not a mandatory cross-project tree. Source status: APPROVED. |

MAE's Common Specs table already includes project intent, topology, shared-layer boundaries, target-project engagement, and Codex-empowered application architecture. Its linked runtime/application details are project context; no runtime implementation correctness was assessed. The neighboring model/index links were checked against the committed trees. No missing relative target was found in the four primary architecture/specification directories.

### Content comparison evidence

Git blob IDs identify byte content, not merely equivalent rendered Markdown. For common same-path files, equal blob IDs establish exact identity.

| Context Atlas → Old Coots surface | Result at the inspected commits |
| --- | --- |
| `Architecture/Craig-Architecture.md` | Identical: `9028db66ce19be88afa33b947b637d08265def42`. |
| `Architecture/Craig-Architecture-Python.md` | Identical: `906f3a438cd8fc40b71b5f534bdb603bb0268577`. |
| `Architecture/Craig-Architecture-AI-Guidance.md` | Different: `ef669ee5a70fc3b673377128c0a68350d068e224` → `670318c8fb3c7177550049617fe1cb9dba929ac8`. Adds section reconciliation Rule 0 and related gap-maintenance wording. |
| `Architecture/Craig-Architecture-Planning-And-Decomposition.md` | Different: `20a011ce26a273fb90207304fde50e70a80a79bc` → `60e3af8b9b08741faaa03893ab859ae313a9a712`. Adds final whole-task CI review and exact-head/evidence coverage. |
| `Architecture/Craig-Architecture-__ai__-Template.md` | Different: `83522377a115166c861fdcdafaf790c29ffca8bd` → `a74ab0ca84527c41c4337a8aaf1c3af4dcec427e`. Adds Rule 0 and current-gap reconciliation. |
| `Architecture/README.md` | Changed to include persistence/migrations in the companion list and reading order. |
| `Architecture/Craig-Architecture-Persistence-And-Migrations.md` | Present in Old Coots; absent from the Context Atlas snapshot. |
| `Architecture/example_ci_scripts/` | All ten common files are byte-identical: one example README, five Python scripts, one TOML rules file, and three workflow files. |
| `Ontology/` | All six common files are byte-identical. |
| `RepoManagement/` | Twelve of thirteen common files are byte-identical; `GitHub/Pull-Request-Operation-Model.md` differs. |
| `AgenticDevelopment/` | Thirty-two of fifty-two same-path files are byte-identical. Old Coots reorganizes protocols beneath Workflows and adds recipes, schemas, QA evidence, authority aids, and catalog entries. Same-path counts alone do not measure renamed-file continuity. |
| Whole common Canon set | Sixty-two of eighty-eight same-path files are byte-identical; the remaining twenty-six differ. |
| Koios architecture set | Its documents are separately written lightweight references. The AI guidance is under `Architecture/AI_Guidance/`; no same-name identity with older text is assumed. |

Of the sixteen common Architecture files, twelve are identical: the ten example files, the core architecture, and the Python supplement. The four changed files are the Architecture index, AI guidance, planning/decomposition, and local-contract template.

### Limited history checks

`git log <inspected-SHA> --follow -- <principal-path>` was consulted for the non-shallow reference objects. MAE's recorded movement includes `731b644` (2026-03-25, promote authoritative docs into root sections) and `d5f6e88` (2026-04-07, move Common specs). Context Atlas's path history includes `0ca219e` (2026-04-17, architecture docs), `6c0af53` (2026-04-18, separate planning/decomposition), and `13e6cca` (2026-04-20, Canon-layer reorganization). Old Coots's principal document traces to `a13aefa0` (2026-04-25, initial scaffold). These observations support the supplied lineage; they do not prove the first private articulation of the philosophy or all adoption decisions. Koios's temporary shallow snapshot cannot establish equivalent earlier path history.

### External terminology research

These sources clarify architectural disciplines rather than determine Craig Architecture's authority. Web content was inspected on 2026-12-02; URLs are mutable external references, not pinned project evidence.

| Source | Use and access limits |
| --- | --- |
| [Robert Martin: The Clean Architecture](https://blog.cleancoder.com/uncle-bob/2012/08/13/the-clean-architecture.html) | Source dependencies versus runtime control, inner policy independence, and boundary data. |
| [Robert Martin: Solid Relevance](https://blog.cleancoder.com/uncle-bob/2020/10/18/Solid-Relevance.html) | SOLID responsibilities and design reasoning. |
| [Alistair Cockburn: original Hexagonal Architecture article](https://alistair.cockburn.us/hexagonal-architecture) | Driving/driven interactions, ports, adapters, and isolated testing. |
| [Python typing: Protocol specification](https://typing.python.org/en/latest/spec/protocol.html) | Structural typing and implicit implementation; distinguished from architectural port ownership. |
| [DDD Community: Evans-derived glossary](https://www.dddcommunity.org/resources/ddd_terms/) | DDD terminology including language, contexts, mapping, entities, values, aggregates, factories, and repositories. |
| [DDD Community: Chapter 14 discussion with Eric Evans](https://www.dddcommunity.org/uncategorized/ch14/) | Model sharing, context relationships, and translation. |
| [Eric Evans: DDD Reference, March 2015](https://www.domainlanguage.com/wp-content/uploads/2016/05/DDD_Reference_2015-03.pdf) | Search-index extracts corroborated the pattern map and Published Language wording. Direct PDF and reference-page retrieval failed; no claim of full-document inspection. |
| [Microsoft: strategic domain analysis](https://learn.microsoft.com/en-us/azure/architecture/microservices/model/domain-analysis) | Strategic/tactical distinction, domain language, and context boundaries. Microservice deployment assumptions are not adopted. |
| [Microsoft: tactical DDD](https://learn.microsoft.com/en-us/azure/architecture/microservices/model/tactical-domain-driven-design) | Entity/value/aggregate/service concepts. Implementation-specific recommendations remain contextual. |
| [Microsoft: domain events](https://learn.microsoft.com/en-us/dotnet/architecture/microservices/microservice-ddd-cqrs-patterns/domain-events-design-implementation) | Domain occurrence versus integration publication. No .NET framework or broker requirement is adopted. |

### Missing, inaccessible, excluded, or deferred material

- The web browser/search tool could not open the four supplied GitHub directory pages. Authenticated Git transport successfully resolved and read all required committed source sets; this did not block the historical study. Source links may still require the reader's repository access.
- Koios's latest remote commit required the independent temporary fetch described above. Its local untracked design and asset collections were neither historical source snapshots nor material authorized for republication.
- Full retrieval of Evans's DDD reference PDF and its reference landing page was unavailable. Accessible primary/official terminology sources and explicitly identified indexed extracts were used instead.
- No persistence/migration supplement or separate CI canon appears in the inspected Context Atlas source set; no corresponding full CI/persistence standard appears in Koios's architecture reference set. Absence here does not imply an architectural ban or complete production scope.
- Simba references resolve to `K:\keven\codex_repo\studies`. At the close of the original four-repository phase, only its location had been checked and substantive assessment was deferred. Craig subsequently authorized the [Simba follow-on study](simba-architecture-study.md); its separate [inventory](simba-source-inventory.md) records the local extract and opinion document. The 255-file counts and pinned commits in this inventory continue to describe the original four reference sets. Nothing in the Simba directory was changed.
- This is not a complete code, release, or implementation audit of any reference project. No reference tests, CI recipes, migration commands, or application code were executed.

### Verification record

At the original four-repository study closeout, before ontology formatting, document-integrity checks passed for all four requested deliverables: ten local links resolved; reference definitions resolved; 327 pinned GitHub file links and nineteen cited line ranges existed in their recorded snapshots; all 255 scoped files were represented; and comparison counts matched Git blobs. All four reference repository branches, HEADs, and porcelain working-tree states matched their intake baseline. Staged whitespace validation (`git diff --cached --check`) passed. These checks support document integrity and source traceability; they do not constitute Craig's architectural approval or an independent review. External terminology URLs were accessed as recorded above, rather than treated as immutable or exhaustively checked websites.

## Notes Or Findings

This inventory establishes provenance and bounded inspection evidence. It does not certify source implementation correctness or create architectural authority.

## Related Artifacts

- [craig architecture historical evolution](./craig-architecture-historical-evolution.md)
- [craig architecture research findings](./craig-architecture-research-findings.md)
- [simba source inventory](./simba-source-inventory.md)
- [README](../../README.md)
