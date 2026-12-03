---
id: craig-architecture-documentation-tools
title: Documentation Tools
summary: Provides reproducible setup, check commands, and proof limits for documentation
  tooling.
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
- tooling
- checks
- setup
- project-binding
related:
- ../docs/Authoritative/Canon/Architecture/LocalContracts/verification-and-trust.md
- ../examples/local-contract-reconciliation.md
- ../examples/verification-packet.md
- ../examples/python/README.md
- ../docs/Authoritative/Canon/Adoption/README.md
supersedes: []
---

# Documentation Tools

## Purpose

Give fast feedback on document structure, local references, authority boundaries, and generated navigation.

## Scope

Repository-owned documentation tools. Commands run from the repository root. Source-ledger checking is a maintainer operation; adopters need no source repositories or ledger to understand the guide.

## Binding Decisions

### Setup

Use Python 3.10 or newer. Create an isolated environment:

```text
python -m venv .venv
```

On Windows, substitute `.venv/Scripts/python.exe` for the following `python` commands. On a POSIX shell, use `.venv/bin/python`. Activation is optional. Install the pinned parser/schema dependencies once:

```text
python -m pip install -r tools/requirements.txt
```

The parser and schema library are development dependencies. The guide's meanings and rules are defined locally.

Diagnostic export and two regression fixtures also require the Git CLI. They use local object databases or new temporary fixture repositories; no remote is fetched. Read-only document/profile/snapshot checks need no Git history.

### Normal verification

```text
python tools/docs.py check
python tools/check_examples.py
python tools/adoption.py check
python -m unittest discover -s tools -p "test_*.py"
```

Each command returns zero on success and nonzero on failure. Read diagnostics instead of changing metadata to disguise a failure. Document checks include catalog freshness.

### Refresh navigation

After indexed metadata changes:

```text
python tools/docs.py catalog
python tools/docs.py catalog --check
```

Generation validates documents first and writes only `catalog.json`. `--check` writes nothing. Each CLI command also supports `--root PATH` for a selected snapshot.

### Check scope

| Check | Evidence |
| --- | --- |
| Safe YAML | YAML 1.1 parses with duplicate keys rejected and unsafe constructors disabled. |
| Document contract | Typed metadata, IDs, dates, lifecycle, class agreement at declared `docs/<class>` regions, body sections, headings, and local template versions/kinds. Nested topic names such as `Authoritative/Canon/Planning` retain their governing regional class. |
| Local references | Supported Markdown and metadata references resolve, including fragments and supersession references. |
| Guide independence | Authoritative documents/templates have no checked external links, research dependencies, or known source-project names in prose. |
| Catalog | Generated navigation matches current authoritative metadata. |
| Source ledger | Dispositions, identities, source-set counts/pins, local destination/evidence records, and optional package assessments are consistent. Pending package work prevents whole-source completion. |
| Illustrative packet | `check_examples.py` checks self-contained example JSON Schemas, result/aggregate/digest/subject/delta consistency and example markers. No commands or remote schema references are executed/fetched. |
| Regression suite | Known invalid and misleading cases fail while supported legitimate cases pass. |

Discovery prunes `.git`, `.venv`, `__pycache__`, `node_modules`, and `.pytest_cache`. It checks other `.md` files, including maintained studies. Native ontology headers are checked separately. Fenced illustrative templates are not mistaken for live metadata or links.

The optional [Python/ORM fixture](../examples/python/README.md) has its own explicit editable install and locally exercised test/migration commands. It is separate from normal documentation validation and is not a required consumer stack.

### Adoption diagnostics

```text
python tools/adoption.py check
python tools/adoption.py export --revision FULL_40_HEX_COMMIT --output NEW_DIRECTORY
python tools/adoption.py verify --snapshot SNAPSHOT_DIRECTORY
```

`check` reads the candidate profile and its exact canonical owners. `export` reads a committed local Git tree without fetching, validates a closed guide selection, creates a small illustrative project under a new directory and writes `spec/snapshot-manifest.json` with per-file hashes. It refuses an existing destination. It does not publish, tag or execute example commands. `verify` checks exact file inventory/hashes, source pin, derived catalog, candidate mapping, project binding and local document closure; no Git history or authoring evidence is needed at the destination. Run the generated project tests separately as explained in its README. `check` also accepts `--root PATH`.

These native diagnostic formats are governed by [consumer snapshots](../docs/Authoritative/Canon/Adoption/consumer-snapshots.md) and [profiles](../profiles/README.md). The source-ledger command `python tools/docs.py sources` remains available only for maintainer authoring records and is excluded from normal consumer checks.

## Constraints

These checks do not contact sources, fetch Git history, execute Markdown commands, evaluate contract scope globs, validate every Markdown extension, prove domain semantics, or provide independent review. Non-authoritative external URLs and paths are optional provenance; their availability is not checked. Internal research links are checked. The local ontology defines document meaning; this checker supports the Markdown forms described above.

A structurally valid verification block is not automatically runnable or executed. The [contract trust guide](../docs/Authoritative/Canon/Architecture/LocalContracts/verification-and-trust.md) and [reconciliation cases](../examples/local-contract-reconciliation.md) explain the distinction. This CLI has no automatic affected-check executor or verification timestamp writer; `docs.py` writes only during catalog generation. Agentic workflow definitions and runtime mapping aids are guide content: the CLI does not validate arbitrary workflow schemas, compare generated runtime output, or run agent workflows.

## Non-Goals

These scripts do not publish, tag, merge, grant approval, or install an application framework. A local pass does not establish CI execution.

## Related Artifacts

- [Adoption and snapshot guidance](../docs/Authoritative/Canon/Adoption/README.md)
- [Profile format](../profiles/README.md)
- [Verification trust](../docs/Authoritative/Canon/Architecture/LocalContracts/verification-and-trust.md)
