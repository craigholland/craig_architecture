---
id: craig-architecture-tools-contract
title: Documentation Tools Local Contract
summary: Validate document contracts and materialize navigation without executing
  document content.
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
- local-contract
- project-binding
related:
- ../__ai__.md
- README.md
- ../docs/Authoritative/Identity/repository-authoring.md
- ../docs/Reviews/local-contract-source-reconciliation.md
- ../docs/Reviews/agentic-development-source-reconciliation.md
- ../docs/Reviews/planning-source-reconciliation.md
- ../docs/Reviews/assurance-source-reconciliation.md
- ../docs/Reviews/adoption-source-reconciliation.md
supersedes: []
---

# Documentation Tools Local Contract

## Purpose

Validate document contracts and materialize navigation without executing document content.

## Scope

`tools/**`, excluding generated Python caches. All commands run against an explicitly selected root or the script-derived repository root.

## Binding Decisions

### Architectural Rules

Use safe parsing. Report malformed data and broken references with nonzero status. Keep checking read-only; catalog generation writes its declared output and explicit diagnostic export writes a new chosen directory. Read-only check/verify operations never write adopted content. Do not fetch source repositories or execute embedded commands. Keep author checks distinct from approval.

### Allowed Dependencies

Python standard library plus pinned PyYAML and jsonschema development dependencies. Optional ORM example dependencies belong to that fixture extra. Inputs are local documents and declared native artifacts. No application framework, credential service, hosted provider, or original source checkout is required.

### Public API / Key Exports

`python tools/docs.py check` checks Markdown and catalog. `catalog` regenerates navigation; `catalog --check` checks freshness. `sources` checks whole-source dispositions, source-set pin agreement, and optional package coverage without contacting source repositories. `check_examples.py --root PATH` validates the fixed illustrative packet/schema set and consistency only. `adoption.py check` validates the exact core mapping, active selection-policy owner and local closure. `export --revision FULL_40_HEX_COMMIT --output NEW_DIRECTORY` reads local Git objects without fetch, validates a closed consumer selection and writes a diagnostic example with the guide under `spec/`. It refuses existing output. `verify --snapshot PATH` takes the exported `spec/` directory and checks inventory/integrity, binding and closure without Git/source research. The generated counting checks and optional local-contract diagnostic commands run separately; they are not executed by export or verify. `--root PATH` selects a snapshot for applicable checks. Library functions are internal CLI/test support, not a published consumer API.

### File Index

- `docs.py`: command routing and output/exit status.
- `doclib.py`: safe metadata, Markdown structure/references, class agreement at declared `docs/<class>` regions, and catalog validation, including native template identities. Deeper topic names do not create another class region.
- `source_ledger.py`: local source identity/count/pin agreement, package coverage, and completed-disposition guards.
- `test_docs.py`: behavioral regressions using temporary fixtures, including regional class acceptance/rejection and controlled malformed/absent/wrong-type native-template ID diagnostics.
- `test_source_ledger.py`: regressions for partial coverage, evidence, pin agreement, and false completion.
- `check_examples.py`: read-only local example JSON Schema and cross-record consistency validation; no packet command execution or reference fetching.
- `test_examples.py`: regressions for misleading result/freshness/digest claims and example markers.
- `adoption.py` and `test_adoption.py`: core ownership/resolution and recorded active selection-policy ownership, immutable consumer export/integrity and meaningful false-claim/dependency regressions.
- `requirements.txt`: pinned YAML and JSON Schema tooling dependencies.
- `README.md`: prerequisites, commands, and proof limits.

### Known Gaps / Future-State Notes

The checker supports documented Markdown forms rather than a complete renderer. It does not infer normative completeness, evaluate contract globs, verify all upstream content, or prove architectural behavior. If validation responsibilities grow, split the library by those concerns while preserving CLI behavior.

### Cross-Folder Contracts

The ontology owns class/template meaning. The repository authoring binding owns maintainer formats; the consumer catalog/profile/snapshot guides own their local native formats. The catalog derives from metadata; the checker cannot silently add authority fields or promote draft proposals.

### Verification Contract

Run from the repository root after the environment setup in the tool instructions:

```text
python tools/docs.py check
python tools/docs.py sources
python tools/check_examples.py
python tools/adoption.py check
python -m unittest discover -s tools -p "test_*.py"
```

Fix or report failures against their owner. Reconcile this section when the actual checks change.

### Verification Evidence

The [integrated readiness assessment](../docs/Reviews/wp13-readiness-assessment.md) records approved core/compatibility selection, completed bounded source treatment, actual author/root/independent checks, six scenario types and fresh approved-policy repeats. Older assessments retain their exact subjects. Check passes are structural/behavioral evidence within stated scope; same-host model reviews, logical context confinement and selected fixture execution do not establish production certification or publication authority.

## Constraints

Preserve inherited authority and reconcile affected sections as current contracts. Dates and check passes do not grant approval or prove semantic correctness.

## Non-Goals

This local binding does not prescribe a consumer's toolchain, authorize publication, or turn known gaps into completed-task history.

## Related Artifacts

- [Parent contract](../__ai__.md)
- [Usage](README.md)
- [Repository authoring](../docs/Authoritative/Identity/repository-authoring.md)
