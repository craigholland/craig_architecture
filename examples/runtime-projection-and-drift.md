---
id: craig-architecture-examples-runtime-projection-and-drift
title: Runtime Projection Ownership and Drift Repair
summary: Shows a standalone mapping, generated versus hand-maintained ownership, and
  honest proof limits.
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
- agentic-development
- worked-example
related:
- ../docs/Authoritative/Canon/AgenticDevelopment/README.md
- ../docs/Authoritative/Canon/AgenticDevelopment/contributor-authority.md
- ../templates/agent-work-record.md
supersedes: []
---

# Runtime Projection Ownership and Drift Repair

## Purpose

Demonstrate portable guidance using a complete locally defined case.

## Scope

A project chooses a runtime orientation file and a generated workflow summary. It uses a local Markdown binding as the durable source, a declared renderer/template, and a local mapping table. No specific runtime product, renderer command, or wire schema is assumed. All outcomes below are illustrative reasoning, not an executed task, independent review, runtime trial, or real approval.

## Binding Decisions

### Selected binding and mapping

The project binding selects one accountable contributor, optional authorized bounded helpers, Markdown work returns, and separate review/publication authority. Its contract says that implementation completion requests review; it does not authorize merge. The example uses these local artifact names as illustrative surfaces, not links to files shipped by this guide.

| Surface | Family and durable source | Maintenance / discovery |
| --- | --- | --- |
| `work-entry.md` | Orientation; links the project contract, task note, and workflow summary. | Hand maintained by the project contributor under the contract. This is the documented entry. |
| `workflow-binding.md` | Project selection of the portable execution/handoff protocol and actual recipient. | Hand maintained; owns the chosen workflow meaning and authority references. |
| `runtime/workflow.md` | Runtime workflow projection of `workflow-binding.md` through `workflow-view.template`. | Generated; source/template/renderer identity and generated notice recorded in the local map. |

Copied protocol references are intended to retain meaning; adapted runtime wording may shorten explanation; derived paths/notices identify representation. None may add permission. The actual renderer and invocation must be supplied by the adopting project before claiming regeneration works.

### Detect and repair a semantic mismatch

A proposed output-only edit changes “return to reviewer” into “merge when checks pass.” Headings, local links, and YAML metadata might still validate. Semantic inspection finds that the output now grants an operation absent from the binding and assignment.

The contributor identifies the unsupported output change, preserves the proposed diff as investigation context, and restores the intended source-to-output path. If automatic merge is actually desired, it prepares that operation/authority decision for the eligible owner; it does not adopt it through generated prose. For this illustrative repair, the owner confirms the existing review return, so the source binding needs no semantic change. Regenerate or restore the output through its declared mechanism, inspect the affected result, and verify that unrelated runtime assets did not change.

### Other ownership cases

If the orientation entry points to a moved file, its owner can repair discovery within existing authorization, then check local resolution. A hand-maintained projection still needs semantic alignment; it is not immune to drift. If generated output needs a lasting wording change that preserves meaning, update the responsible template/binding according to the selected maintenance strategy rather than rely on an edit that the renderer will overwrite.

If “mixed” maintenance is proposed for a generated summary plus manual notes, define exact regions, preservation/merge behavior, and validation. Until those exist and are verified, “mixed” is an unresolved preservation design, not permission to overwrite manual content. A local output flag cannot change the authoritative maintenance strategy.

### Proof ledger for this case

This is a reasoned example. No renderer was executed, no runtime discovery was observed, and no agent complied with these files in a trial. An adopter's completed record would separately identify parse/reference checks, generation comparison with exact inputs, semantic inspection, and any live discovery/execution observations. Each supports a different claim; the repository's Markdown checker cannot establish all four.

## Constraints

The example choices bind this case only. Apply the real project assignment, contracts, checks, and authority before taking actions.

## Non-Goals

No required roster, inheritance hierarchy, provider, schema, or runtime. No external message or publication action is authorized.

## Related Artifacts

- [Agent routes](../docs/Authoritative/Canon/AgenticDevelopment/README.md)
- [Authority owner](../docs/Authoritative/Canon/AgenticDevelopment/contributor-authority.md)
- [Work record aid](../templates/agent-work-record.md)
