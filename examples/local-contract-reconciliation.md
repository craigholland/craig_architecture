---
id: craig-architecture-local-contract-reconciliation-example
title: Contract Drift and Reconciliation Cases
summary: Demonstrates unchanged guidance, fact updates, invariant-preserving drift
  repair, and structural verification limits.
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
- example
- local-contracts
- reconciliation
- verification
related:
- ../docs/Authoritative/Canon/Architecture/LocalContracts/reconciliation-and-authority.md
- ../docs/Authoritative/Canon/Architecture/LocalContracts/verification-and-trust.md
- ../templates/contract-reconciliation.md
- local-contract-subtree.md
- multi-boundary-change.md
- ../docs/Authoritative/Identity/approval-and-deviation-policy.md
supersedes: []
---

# Contract Drift and Reconciliation Cases

## Purpose

Help a contributor choose a proportionate response when implementation, local guidance, and check evidence disagree.

## Scope

Reasoned cases using the self-contained [governed subtree](local-contract-subtree.md), the [tool usage contract](../tools/README.md), and the illustrative [booking change](multi-boundary-change.md). Proposed edits below are hypothetical and are not permissions to change policy. The examples distinguish expected checker behavior from approval or runtime proof.

## Binding Decisions

### Case 1: accurate contract, unchanged meaning

A new supported-input regression in the existing test module can leave its responsibility, dependency rules, public CLI, and checks unchanged. Read the affected contract and implementation; if the description remains correct, report that review in the handoff. A freshness heuristic demanding a prose edit would not make an invented rule or completion bullet useful.

### Case 2: current fact changed

If a CLI option is renamed, update the implementation and actual callers, usage, verification examples, local exports/assumptions, and meaningful checks. Read each affected contract section as a whole. A completion note in known gaps does not fix an obsolete command. The ordinary fact update remains within its authorized scope unless the change also alters a governing requirement.

### Case 3: dependency violation found

Suppose a proposed checker imports an undeclared provider client and fetches an external schema while checking documents. The current tools contract declares its dependencies and local-input/no-fetch/no-document-execution boundary. Do not add a bullet allowing the client merely to make the proposed code appear compliant.

First consider a compatible implementation using the actual locally supplied schema/input. If a different capability is genuinely needed, make its scope, consequences, and affected rule owner concrete and route the decision. Continue independent compatible work. A permitted project technology choice is different from a local file attempting to waive inherited meaning.

### Case 4: known gaps became history

A statement such as `The previous task added source checks` describes completed work. If the continuing responsibility matters, state it in the file index/public surface as current truth; put completed-task evidence in the appropriate review/planning/version-history record. Keep only unresolved present limitations in known gaps, such as the checker's declared lack of semantic or glob interpretation.

### Case 5: green structure, unverified command

| Controlled input or claim | Expected observation | Correct interpretation |
| --- | --- | --- |
| Remove a required contract subsection heading | Structural validation fails. | This catches the repository's bound layout, not every semantic defect. |
| Replace command text with a nonexistent command while keeping valid structure | Document checking can still pass. | Reading/shape validation does not prove command availability or execution. |
| Put a file-writing command in a valid fenced verification block | Document checking does not run it. | The parser is not a command executor; separate authorized execution would be needed. |
| Edit only a review/verification date | No semantic truth follows from the new date. | Evidence still needs actual inputs, commands/results, and review scope. |
| A command runner discovers no steps | No expected commands have been demonstrated. | Report discovery/selection limits; do not treat zero work as proof that required checks passed. |

Controlled-copy observations can test these boundaries without corrupting the working contract. Such observations are author verification of the checker; they do not establish independent review, actual correctness of an embedded command, or agent adherence.

### Case 6: preserve an invariant across owners

The [availability walkthrough](multi-boundary-change.md) adds an informational read result without bypassing booking's authoritative overlap decision. Its application, adapter, and delivery assumptions are reconciled together. Importing private persistence objects into presentation and changing the contract to permit that shortcut would alter the protected boundary. A recent contract edit or passing unrelated document check would not resolve that architectural issue.

## Constraints

The examples apply the approved [approval policy](../docs/Authoritative/Identity/approval-and-deviation-policy.md). Compatible routine work uses existing authorization. Rule changes, deviations, actual command execution, independent review, and publication retain their respective owners and scopes.

## Non-Goals

No real provider client is installed, broken contract adopted, automated command runner enabled, or exception approved by these cases.

## Related Artifacts

- [Reconciliation guidance](../docs/Authoritative/Canon/Architecture/LocalContracts/reconciliation-and-authority.md)
- [Verification trust](../docs/Authoritative/Canon/Architecture/LocalContracts/verification-and-trust.md)
- [Reconciliation aid](../templates/contract-reconciliation.md)
- [Illustrative subtree](local-contract-subtree.md)
