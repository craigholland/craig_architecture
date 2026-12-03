---
id: craig-architecture-docs-planning-maintainer-entry
title: Maintainer Entry
summary: Keep repository authoring routes outside consumer requirement closure.
doc_class: planning
template_refs:
  metadata: base_metadata@1.0.0
  content: planning_content@1.0.0
status: active
created: '2026-12-02'
last_reviewed: '2026-12-03'
owners:
- craig-holland
tags:
- adoption
- candidate
related:
- ../../AGENTS.md
- ../../__ai__.md
- initial-release-buildout.md
- buildout-status.md
- adoption-and-versioning-candidates.md
- ../Reviews/lighthouse-source-reconciliation.md
supersedes: []
---

# Maintainer Entry

## Objective

Route authorized contributors to live repository instructions and buildout evidence.

## Inputs

[Contributor entry](../../AGENTS.md), [root contract](../../__ai__.md), [authoring binding](../Authoritative/Identity/repository-authoring.md), [operation binding](../Authoritative/Identity/repository-operations.md).

## Proposed Work

### Current maintenance

- [DACE G2 execution and scoped authority](dace-g2-execution.md) gives the current gate, assignments and temporary delegation; use the [issue register](dace-issue-register.md) and [live DACE issue](https://github.com/craigholland/craig_architecture/issues/2) for the bounded work and handoffs.
- [Frozen comparison](dace-comparison-addendum.md), [baseline trials](../Reviews/dace-11a-baseline-trials.md), and [preservation checkpoint](../Reviews/dace-g2-preservation.md#per-increment-review-rule) explain the comparison subjects and what each increment must preserve. Keep different subjects and fixture corrections distinct; prior evidence is not a fresh final trial.
- [Repository checks](../../tools/README.md) supplies setup and exact commands. Use the relevant local contract, run the declared document/catalog, source, example, adoption and tool checks, and report their actual scope. `python tools/docs.py sources` checks the disposition ledger; it does not establish semantic approval.

### Earlier buildout and research

The [initial buildout plan](initial-release-buildout.md), [buildout status](buildout-status.md), [adoption candidates](adoption-and-versioning-candidates.md), [integrated readiness assessment](../Reviews/wp13-readiness-assessment.md), and [H02–H08 source reconciliation](../Reviews/lighthouse-source-reconciliation.md) remain available with their original subjects. These are maintainer references, not prerequisites for reading the guide or adopting a practice.

## Sequencing

Read the current, bounded assignment and verify its actual authority before editing or publishing. For ordinary use, start with [guide navigation](../README.md) or [Adoption routes](../Authoritative/Canon/Adoption/README.md), not the records above.

## Risks And Unknowns

Source closure, independent review, candidate activation and publication remain distinct gates.

## Exit Criteria

Current maintenance inputs are discoverable without becoming required consumer reading.

## Related Artifacts

- [DACE execution plan](dace-execution-plan.md)
- [DACE consolidation analysis](../Reviews/dace-07-consolidation-analysis.md)
- [Repository checks](../../tools/README.md)
