---
id: craig-architecture-local-contract-subtree-example
title: A Small Governed Subtree
summary: Uses the actual repository contract tree to show parent coverage, child refinement,
  reading routes, and runnable checks.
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
- scope
- verification
related:
- ../docs/Authoritative/Canon/Architecture/LocalContracts/README.md
- ../__ai__.md
- ../docs/__ai__.md
- ../tools/__ai__.md
- ../tools/README.md
- local-contract-reconciliation.md
supersedes: []
---

# A Small Governed Subtree

## Purpose

Show a useful small ownership tree without requiring a separate contract for every source directory.

## Scope

This repository's actual root, documentation, and tools contracts. The example describes current paths and commands; hypothetical changes below are labeled. This is a worked route, not a separate consumer application or an agent adherence trial.

## Binding Decisions

### Actual ownership tree

```text
AGENTS.md                    contributor entry
__ai__.md                    common project contract
docs/
  __ai__.md                  documentation refinement
  Authoritative/Canon/...    covered by documentation contract
tools/
  __ai__.md                  checker/tooling refinement
  docs.py                    command routing
  doclib.py                  document and catalog checks
  source_ledger.py            source-disposition checks
templates/                   covered by root contract
examples/                    covered by root contract
```

| Path or task | Applicable contract route | What the contributor learns |
| --- | --- | --- |
| Change tool validation | [Root](../__ai__.md), [tools](../tools/__ai__.md), actual implementation/tests. | Safe local parsing, declared dependencies, no document-command execution, public CLI, and verification limits. |
| Change a topic guide | Root, [documentation](../docs/__ai__.md), topic/ontology owner and consumers. | Classification, inherited authority, local references, and catalog consequences. |
| Change an authoring aid/example | Root, governing topic, metadata/content templates. | Example scope and actual requirements owner; no copied placeholders as adopted policy. |
| Add a nested helper under tools | Root and tools if their current scope remains adequate. | Another directory alone does not require another contract. |

The child contracts refine common guidance; they do not replace its authority. This tree is a project binding, not the only valid layout for an adopter. Existing generated-environment/cache exclusions remain explicit. The selective indexes orient contributors without listing every document or source line.

### A small compatible change

Suppose a contributor adds a regression case to `tools/test_docs.py` for a supported metadata shape. Read the tool contract, the relevant parser/test code, and its public consumers. If the work changes no responsibilities, dependencies, command surface, verification meaning, or cross-folder assumption, the existing contract can remain accurate. Record its deliberate review in the ordinary handoff rather than editing it just to create a diff.

If the change instead adds a public CLI behavior or alters supported metadata, reconcile the owning binding, tool contract, usage, tests, and relevant consumers together. Metadata class/template meaning still belongs to the ontology; a tool implementation cannot silently add a new universal axis.

### Actual local commands

Use the prerequisites in [tool setup](../tools/README.md). From the repository root, run the following with the isolated environment's interpreter (`.venv/Scripts/python.exe` on Windows or `.venv/bin/python` on POSIX):

```text
python tools/docs.py check
python tools/docs.py sources
python -m unittest discover -s tools -p "test_*.py"
```

When indexed metadata changes, regenerate `catalog.json` with `python tools/docs.py catalog`, then check freshness with `python tools/docs.py catalog --check`. Catalog generation is the declared write; the normal checks read local inputs and do not execute fenced commands. These are this repository's real commands, not universal adopter tools.

### Interpret the result

Document checks inspect supported structure, references, local-contract headings, and catalog freshness. They do not evaluate contract globs, discover every consumer, check arbitrary Python imports, run each command printed in a contract, or prove semantic truth. The regression suite examines checker behavior, not whether a new agent can independently adopt the architecture.

An author can inspect scope coverage from these three contracts and current paths. That is a reviewed scope claim; it is not evidence that a generic nearest-file algorithm understood every declared exclusion. The [reconciliation cases](local-contract-reconciliation.md) demonstrate the consequence of this distinction.

## Constraints

No original source checkout, hosted CI, credential, or external publication is required for these local repository checks. A copied repository can exercise the same structural checks; that is distinct from a consumer adoption or production portability proof.

## Non-Goals

No extra contract under every canon topic, runtime framework, configured CI provider, or claim that the hypothetical regression change was implemented is supplied.

## Related Artifacts

- [Contract routes](../docs/Authoritative/Canon/Architecture/LocalContracts/README.md)
- [Tools contract](../tools/__ai__.md)
- [Documentation contract](../docs/__ai__.md)
- [Reconciliation cases](local-contract-reconciliation.md)
