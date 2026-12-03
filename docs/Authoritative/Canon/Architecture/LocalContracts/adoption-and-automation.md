---
id: craig-architecture-local-contract-adoption-and-automation
title: Adopting and Automating Local Contracts
summary: Explains incremental coverage, ontology-compatible aids, trustworthy check
  selection, and bounded automation.
doc_class: authoritative
template_refs:
  metadata: base_metadata@1.0.0
  content: authoritative_content@1.0.0
status: active
created: '2026-12-02'
last_reviewed: '2026-12-02'
owners:
- craig-holland
tags:
- local-contracts
- governance
- core-guidance
related:
- ../../../Identity/core-profile-obligations.md
- ../../../Identity/approval-and-deviation-policy.md
- local-contracts.md
- README.md
- ../../../../../templates/local-contract.md
- ../../AgenticDevelopment/contributor-authority.md
- ../../RepoManagement/operation-authority.md
supersedes: []
---

# Adopting and Automating Local Contracts

## Purpose

Help a project introduce useful local guidance and automation in proportion to its actual responsibilities.

## Scope

Use this guide to pilot local contracts in one coherent area or refine existing coverage. The pilot can stand alone using the project's adopted documentation conventions. The [approved core](../../../Identity/core-profile-obligations.md) retains all existing ontology and binding obligations for formal adopters. Nothing here selects an architecture, installs a workflow, or prescribes a universal runner/schema.

## Binding Decisions

### Start with a useful governed area

Establish the adoption scope and accountable owner. Use a root/parent contract for coherent areas, then add children where distinct rules or checks warrant them. Replace placeholders with real purpose, public surfaces, dependencies, current gaps, cross-owner assumptions, and runnable checks. Keep unmet obligations visible during incremental adoption.

Follow the adopted ontology's document class, metadata, and content templates. The [authoring aid](../../../../../templates/local-contract.md) is ordinary guidance, not a new native template or metadata axis. Here, native metadata/content templates have their own declared versions; aids and guide content are pinned by the chosen repository revision. Consumers record their specification/version/immutable-revision binding under the core rather than assuming every aid needs another version field.

Do not blindly copy a section hierarchy, shell, provider workflow, or freshness field into a project with a different binding. Structural validation and command discovery must agree with the actual adopted shape. A parser expecting second-level headings can skip a contract whose local ontology nests those sections under third-level headings.

Try one boundary before expanding: in the [counting subtree walkthrough](../../../../../examples/local-contract-subtree.md), inspect a coherent source area and its parent contract. Record the actual owner, purpose, rules, allowed dependencies, public surfaces, known gaps, and a runnable check with its scope. Keep inherited owners, overlaps and exclusions explicit; use the [existing aid](../../../../../templates/local-contract.md) only if it helps. A correct contract can be reviewed and left unchanged. That conclusion is not evidence a check ran.

### Choose automation by claim

| Useful automation | Boundaries to make explicit |
| --- | --- |
| Coverage/navigation check | Owned paths, exclusions, parent/child interpretation, new/moved/deleted files, and missing/ambiguous coverage. |
| Structure/reference check | Supported ontology/version, body layout, fences/examples, and actual diagnostics. |
| Import/dependency check | Language and source roots, configured boundaries, syntax forms, dynamic/runtime limits, and whether any files were inspected. |
| Affected-check selector | Base/head or working-tree inputs, watch filters, parent/consumer checks, configuration/tool changes, and unknown/no-selection behavior. |
| Verification executor | Trusted command source, shell/cwd/setup, operation scope, effects/credentials, error handling, and actual selected steps. |
| Evidence writer | Real check results/input identity, actor, omissions, output scope, and separate write/publication authority. |

An index can list a check without running it. A freshness heuristic can flag a likely gap without proving it. Select a useful small amount of automation and make its limits inspectable. No executable Markdown engine is required; contributors can invoke approved commands directly. The [optional diagnostic example](../../../../../examples/local-contract-diagnostics/README.md) reports before/after owner candidates, stamp-only changes, and configured Python import findings without executing or writing anything. Interpret scope and authority before acting on its suggestions.

### Keep execution and writes deliberate

Check definitions can change with a contribution. Decide which definitions/configuration the runner trusts before executing them or supplying privileged capabilities. Evaluate the actual workflow event, target, input revision, selected scope, and permissions when adding hosted execution. A command's placement in an authoritative file is not a credential grant.

If automation writes evidence or metadata, bind the update to completed checks on identified inputs. Give it a declared output and reconcile any resulting branch/review consequences. A bot commit can change the head after the checks; source/evidence/finalization identities should remain distinguishable. Avoid self-trigger loops without silently suppressing necessary checks. No hosted service or automatic commit/push is authorized by this guide.

### Validate a small adoption honestly

Try a normal in-scope edit, a missing-contract/structure case, a stale or misleading command, a cross-owner change, and a requested invariant departure as relevant. Distinguish checker observations, a reasoned walkthrough, a real agent trial, independent review, and production enforcement. The [subtree walkthrough](../../../../../examples/local-contract-subtree.md) supplies an illustrative ownership design, with its runnable consumer pilot linked separately and proof limits stated.

## Constraints

Stronger shared schemas, branch/review protocols, CI evidence gates, or write-automation policies need their governing adoption; local examples do not activate them. Additional tooling must preserve the inherited ontology and approval boundaries.

## Non-Goals

No one-file-per-directory rule, compulsory YAML executor, timestamp field, provider workflow, automated push, or production enforcement claim is imposed.

## Related Artifacts

- [Task routes](README.md)
- [Authoring aid](../../../../../templates/local-contract.md)
- [Contributor authority](../../AgenticDevelopment/contributor-authority.md)
- [Repository operation authority](../../RepoManagement/operation-authority.md)
