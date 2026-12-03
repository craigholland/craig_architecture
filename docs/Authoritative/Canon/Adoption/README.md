---
id: craig-architecture-docs-authoritative-canon-adoption-readme
title: Adoption Routes
summary: Choose a small reading route that resolves an adoption task completely.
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
- adoption
- navigation
related:
- README.md
- ../../Identity/core-profile-obligations.md
- ../../Identity/approval-and-deviation-policy.md
supersedes: []
---

# Adoption Routes

## Purpose

Find a practice that solves today's problem, or bind and assess the formal core.

## Scope

Application guidance under the approved [core obligations](../../Identity/core-profile-obligations.md) and [approval policy](../../Identity/approval-and-deviation-policy.md). These decisions retain requirement ownership. The approved selection/version policy governs core activation and compatibility; release assignment and publication remain separately scoped.

## Binding Decisions

### Pick a practice for the problem

To use an individual practice, read its owning explanation, genuine prerequisites, and applicable local contracts. Related links do not select other practices or expand scope. Read the linked ontology before interpreting a document as binding. The [documentation ontology](../Ontology/Documentation-Ontology.md) explains class, status, scope and authority. Selective use does not waive existing bindings or make a formal core claim.

| Problem and owning practice | Nature | Adoption relationship | Technology scope | Start with |
| --- | --- | --- | --- | --- |
| A contributor cannot find local rules: [local-contract pilot](../Architecture/LocalContracts/adoption-and-automation.md#start-with-a-useful-governed-area). | Working practice. | Useful independently; formal core retains its ontology and binding obligations. | Portable. | Know the accountable owner and project documentation conventions; [try one subtree](../../../../examples/local-contract-subtree.md). |
| A change may affect several contracts: [diagnostic example](../../../../examples/local-contract-diagnostics/README.md). | Optional mechanism. | Independent diagnostic, not required verification or permission. | Python standard library; import scan is Python-specific. | Supply snapshots, declared roots/exclusions and module prefixes; run the disposable tests. |
| Turn an assignment into a reviewable change: [task intake](../Planning/task-contracts-and-intake.md) and [assembled handoff](../Planning/assembled-review-and-handoff.md). | Worked delivery recipe. | Select the applicable steps; publication needs actual authority. | Portable; PR route only where the project uses it. | Confirm the actual scope, input state and check entry; [follow one task](../../../../examples/single-contributor-workflow.md#optional-feature-pr-delivery). |
| Diagnose a failed check or disposition a finding: [capability methods](../AgenticDevelopment/capability-catalog.md#diagnose-recover-and-rework). | Practical methods. | Use on the affected work without selecting a workflow. | Portable. | Preserve the failed state and identify the accountable owner; [see a worked review](../../../../examples/review-and-rework.md). |
| Assess a result without overstating evidence: [review and findings](../Verification/independent-review-and-findings.md). | Evidence/review practice. | Independently useful; review is distinct from approval to act. | Portable, no hosted provider. | Name the criteria, checked revision and actual reviewer; [use the worked record](../../../../examples/review-and-rework.md). |
| Choose a Python source convention: [Python supplement](../Supplements/Python/README.md). | Stack guidance and a separately selectable standard. | Using Python does not activate the [implementation standard](../Supplements/Python/implementation-standard.md). | Python. | Identify the covered source and actual tooling; [inspect the runnable example](../../../../examples/python/README.md). |
| Govern how migration revisions originate: [generated-revision-origin policy](../Supplements/Python/orm-and-migrations.md#selectable-generated-revision-origin-policy). | Explicitly selectable engineering policy. | Applies only when selected for a named migration scope. | Selected SQLAlchemy/Alembic route. | Bind the approved command and supported environments; inspect the [disposable migration example](../../../../examples/python/README.md#setup-and-tested-commands). |

### Bind or assess the core

| Task | Route | Concrete result |
| --- | --- | --- |
| Start adoption | [Binding and scope](binding-and-scope.md), [profiles](profiles-and-obligations.md), [binding aid](../../../../templates/project-binding.md). | Exact revision, owner, covered paths, choices, conditional applicability and honest gaps. |
| Find a requirement | [Profile directory](../../../../profiles/README.md), [catalog/resolution](catalog-and-resolution.md), owning decision. | Requirement owner and applicable explanation without treating examples as obligations. |
| Make a local choice or departure | [Decisions and deviations](decisions-and-deviations.md), [deviation aid](../../../../templates/deviation-record.md). | Choice, stronger local rule, approved departure or unmet core gap classified correctly. |
| Upgrade | [Version and compatibility](version-and-compatibility.md), [upgrade aid](../../../../templates/upgrade-assessment.md). | Compared immutable states, affected requirements/consumers, approval and migration evidence. |
| Work without authoring history | [Consumer snapshots](consumer-snapshots.md), [tool usage](../../../../tools/README.md). | Locally closed diagnostic snapshot and an explicit example binding. |

For formal adoption, apply the [active core](../../../../profiles/core.md), existing ontology obligations, and [approved selection/version policy](../../Identity/initial-profile-and-version-policy.md). Pin an immutable revision and record scope, applicability, evidence and gaps. Use the existing owners above to assess conformance or deviations; independent practice use is not a substitute. For architecture work, use [task navigation](../../../README.md).

## Constraints

Use the exact adopted revision and actual scope. A catalog, example, passing checker, or draft profile does not establish approval or conformance.

## Non-Goals

No mandatory language, model hierarchy, framework, provider, document-per-directory layout, or adoption of every catalog entry.

## Related Artifacts

- [Adoption routes](README.md)
- [Core obligations](../../Identity/core-profile-obligations.md)
- [Approval policy](../../Identity/approval-and-deviation-policy.md)
