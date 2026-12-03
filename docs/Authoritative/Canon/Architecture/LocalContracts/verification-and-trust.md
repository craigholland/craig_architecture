---
id: craig-architecture-local-contract-verification-and-trust
title: Contract Verification, Freshness, and Trust Limits
summary: Separates structure, command execution, checked inputs, semantic review,
  and the meaning of freshness evidence.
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
- ../../Persistence/recovery-and-verification.md
- ../../../../../examples/local-contract-subtree.md
- ../../../../../examples/local-contract-reconciliation.md
supersedes: []
---

# Contract Verification, Freshness, and Trust Limits

## Purpose

Make verification useful without letting a green check or updated timestamp claim more than actually happened.

## Scope

Use when defining, running, recording, or interpreting local verification. This explains the [core](../../../Identity/core-profile-obligations.md) obligations for actual checks, checked state, omissions, and review. It selects no universal CI evidence schema or command runner.

## Binding Decisions

### Distinguish the evidence layers

| Observation | What it can establish | What still needs assessment |
| --- | --- | --- |
| Structure/reference validation | Declared metadata/sections/links match the checker and input scope. | Whether prose is true, a command runs, or a dependency rule is enforced. |
| Successful command execution | That command returned the observed result against the identified inputs/environment. | Whether it selected meaningful checks and covered the affected behavior. |
| Changed-path/freshness heuristic | A suspicious ownership/edit pattern according to its range and filters. | Whether an unchanged contract was reviewed or an edited one is semantically correct. |
| Semantic/architectural review | Findings about the inspected implementation, rules, and assembled behavior. | Uninspected scope, actual independence, and reserved approval. |
| Approval | An eligible decision-maker accepted a stated scope/revision under its authority. | Authorization for a separate publication/deployment operation. |

Zero exit status with no selected files, no discovered steps, or an unsupported section format need not mean the expected verification ran. Record what was actually selected/executed and what was skipped. A timestamp writer cannot establish that the checks it describes passed.

### Make the verification contract runnable

Give actual commands, working directory, prerequisites, relevant environment/input assumptions, intended scope, result interpretation, and failure handling. Separate fast rule/structure checks from real integration or manual assessment where the promise needs those boundaries. A placeholder command is an authoring prompt, not an implemented check.

Reading a command does not authorize arbitrary execution. Apply the current task and operation authority to the actual command, target, and effects. Existing compatible authorization remains usable. Treat a contract executor as code execution with its declared trust boundary, rather than as harmless Markdown parsing.

### Identify the checked state honestly

Record the relevant commit or input fingerprints, tool/configuration state, actor, commands/results, and omitted scope. An evidence-writing commit can differ from the checked input commit. A digest can refer to raw bytes or a declared normalization; line-ending conversion can change raw bytes without changing meaning. Do not invent a self-referential final hash to fill a record.

A field such as last reviewed describes its declared review meaning; a last verified record describes actual technical evidence if available. Neither automatically establishes the other. Without CI, say there is no CI result rather than labeling an author run as CI. Keep prior assessments tied to their actual inputs instead of refreshing old evidence to look current.

### Reassess after change and on failure

After a material post-check change, determine which evidence is invalidated and rerun the affected checks. Report known failure, unavailable prerequisite, omitted check, and unresolved result distinctly. Repair the implementation/check or route a genuine governing change; deleting a required check or weakening a rule just to obtain green output is a change in meaning.

The [small-subtree example](../../../../../examples/local-contract-subtree.md) describes illustrative counting-tool commands and their limits; its linked consumer pilot supplies the runnable smaller fixture. The [reconciliation cases](../../../../../examples/local-contract-reconciliation.md) show why structural acceptance can coexist with misleading verification text.

## Constraints

Source freshness, semantic truth, independence, runtime behavior, and approval are different claims. A check supports only the boundary and inputs it actually examined. Broader CI/release evidence requirements belong to their own adopted owners.

## Non-Goals

No mandatory timestamp bot, universal proof artifact, blanket rerun of unrelated checks, or rule that automation can approve architecture is introduced.

## Related Artifacts

- [Task routes](README.md)
- [Recovery evidence](../../Persistence/recovery-and-verification.md)
- [Small-subtree example](../../../../../examples/local-contract-subtree.md)
- [Reconciliation cases](../../../../../examples/local-contract-reconciliation.md)
