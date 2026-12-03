---
id: craig-architecture-example-local-contract-diagnostics
title: Optional Local Contract Diagnostics
summary: Demonstrate read-only candidate, stamp, and static import diagnostics.
doc_class: authoritative
template_refs:
  metadata: base_metadata@1.0.0
  content: authoritative_content@1.0.0
status: active
created: 2026-12-03
last_reviewed: 2026-12-03
owners: [craig-holland]
tags: [worked-example, local-contracts, diagnostics]
related:
- ../../docs/Authoritative/Canon/Architecture/LocalContracts/adoption-and-automation.md
- ../../docs/Authoritative/Canon/Architecture/LocalContracts/verification-and-trust.md
supersedes: []
---

# Optional Local Contract Diagnostics

## Purpose

Use a small read-only example to surface which contracts or dependencies deserve inspection before choosing checks or editing files.

## Scope

`diagnostics.py` uses Python 3.10+ and the standard library. Supply local snapshots and explicit paths/prefixes. Nothing reads Git configuration, imports project modules, runs Markdown or writes evidence. The [local-contract owner](../../docs/Authoritative/Canon/Architecture/LocalContracts/adoption-and-automation.md) explains when this optional practice helps.

## Binding Decisions

### Try it on disposable fixtures

From the guide repository root, run:

```text
python -B -m unittest discover -s examples/local-contract-diagnostics -p "test_*.py" -v
```

The tests construct disposable before/after trees and invoke the following entry points. The names below illustrate inputs for two snapshots you already prepared; they are not paths in this repository.

```text
python -B examples/local-contract-diagnostics/diagnostics.py candidates old new --root src --exclude src/generated --change R src/old/item.py src/new/item.py --change D src/old/retired.py
python -B examples/local-contract-diagnostics/diagnostics.py stamp old/src/__ai__.md new/src/__ai__.md
python -B examples/local-contract-diagnostics/diagnostics.py imports new/src --inner app.domain --forbid app.adapters
```

- **Candidates:** provide changes explicitly: `A PATH`, `M PATH`, `D PATH` or `R OLD NEW`. Moves consult both snapshots; deletes consult the old one. Repository-relative roots and exclusions are directory prefixes; the search can surface an ancestor contract above a selected root. Nearest means **candidate**, not governing truth. Read declared scope, exclusions, inherited rules and overlapping authority before deciding which contracts apply. No candidate, exclusion and an unchanged reviewed contract are different outcomes; none automatically demands an edit.
- **Stamp:** the example recognizes one ATX section titled `Last Verified (CI)` outside fences. Changing only its contents is a warning, not proof a check ran; compare the checked state, command, scope and actual result. No stamp is written or required. This is a deliberately narrow Markdown convention.
- **Imports:** choose the directory above the importable packages and configure dotted inner/forbidden prefixes. The scan reports static import syntax, including resolved relative imports and potential submodule targets in `from` imports; aliases, type-checking blocks and other statically present code are inspected, not executed. Reported targets are candidates under the configured rule, not proof of runtime reachability. Exit 1 means findings or zero inspected files; input/parse errors exit nonzero. Candidate and stamp reports are observations, not failure gates.

## Constraints

This example makes no authority decision, evaluates no project contract globs, tracks no implicit Git changes, and cannot resolve dynamic imports, environment-dependent wiring or all package re-exports. Use projects' actual verification commands separately. The test suite compares file inventories and bytes before and after its CLI cases.

## Non-Goals

No shared configuration schema, executable Markdown steps, timestamp update, writeback, CI installation or compulsory gate.

## Related Artifacts

- [Choose automation by claim](../../docs/Authoritative/Canon/Architecture/LocalContracts/adoption-and-automation.md#choose-automation-by-claim)
- [Verification and trust](../../docs/Authoritative/Canon/Architecture/LocalContracts/verification-and-trust.md)
- [Reviewed-but-unchanged example](../local-contract-reconciliation.md)
