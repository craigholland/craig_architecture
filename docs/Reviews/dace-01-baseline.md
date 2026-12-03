---
id: craig-architecture-dace-01-baseline
title: DACE-01 Read-Only Baseline and G0 Findings
summary: Record reproducible pinned-repository counts, static task reading costs, duplication candidates, corrective findings and preservation limits before intervention.
doc_class: reviews
template_refs:
  metadata: base_metadata@1.0.0
  content: general_content@1.0.0
status: active
created: '2026-12-03'
last_reviewed: '2026-12-03'
owners:
- craig-holland
tags:
- dace
- baseline
- context-efficiency
related:
- ../Planning/DACE-master-specification.md
- ../Planning/dace-execution-plan.md
- post-pass-a-independent-review.md
- dace-assets/baseline.json
- dace-assets/baseline-checks.json
- dace-assets/preservation.json
- dace-assets/measure_inventory.py
- dace-assets/original-master-specification.txt
supersedes: []
---

# DACE-01 Read-Only Baseline and G0 Findings

## Context

Craig approved the seven DACE refinements and authorized specification correction, the read-only inventory and proposed issue decomposition on 2026-12-03. Remote main was freshly fetched as **`210a98b3eb50a3675b4005881c3825835dcdc905`**, the merge of Pass A PR 1. The existing checkout's implementation tree matched it. Work uses local branch `dace/g0-inventory-and-plan`; no push, issue creation, dispatch, substantive restructuring, normative change, corrective patch, release assignment or publication occurs in G0.

Measurements read only Git blobs at that full commit. The supplied draft specification was an untracked new file; its exact original bytes/digest are retained as [maintainer input](dace-assets/original-master-specification.txt). The corrected specification and all new DACE outputs are excluded from the baseline. [Preservation evidence](dace-assets/preservation.json) records original working hashes and Git identities for all 296 baseline files, including the five core/policy/profile artifacts, the 395-entry source ledger and all 87 earlier review artifacts. Their contents are unchanged. No earlier assessment is rewritten to claim a later subject.

## Content

### Reproducible methodology and boundary

The one-off [measurement utility](dace-assets/measure_inventory.py) is an inspectable maintainer evidence artifact, not a consumer API, dependency resolver or new framework. It reads the pinned Git tree, records every path/blob/byte count/SHA-256, decodes UTF-8-sig, normalizes CRLF to LF for reading counts only and counts each file independently. Literal full Markdown includes metadata, code fences, tables and links; body-only values are separate. Word counts use the exact regular expression in [native evidence](dace-assets/baseline.json).

Token estimates use **tiktoken 0.12.0**, **o200k_base**, with the rank-table digest and observed dependency/interpreter/platform versions recorded. They estimate the size of supplied documentation, not actual model-reported/billed usage, the agent's hidden instructions or its provider-specific tokenizer. Full/body/metadata counts are separately tokenized; tokenization across boundaries is not perfectly additive. The fixed version/encoding is an analytical comparison choice, not a required adopter stack. The optional disposable measurement environment leaves repository/tool dependencies unchanged. [Official tokenizer implementation](https://github.com/openai/tiktoken) and the [pinned package](https://pypi.org/project/tiktoken/0.12.0/) identify the implementation used.

Reproduce from the repository root in a new disposable environment:

```text
python -m venv NEW_MEASUREMENT_ENV
NEW_MEASUREMENT_ENV/Scripts/python.exe -m pip install "tiktoken==0.12.0" "PyYAML==6.0.4"
NEW_MEASUREMENT_ENV/Scripts/python.exe docs/Reviews/dace-assets/measure_inventory.py --root . --revision 210a98b3eb50a3675b4005881c3825835dcdc905 --output NEW_BASELINE_JSON
```

The evidence includes the script digest and observed transitive versions. For exact-environment repetition, pin those observed versions too; otherwise compare their recorded drift before attributing differences. The first encoding load may retrieve the encoding data; subsequent measurement reads no project source remotely. No embedded documentation commands are evaluated by the inventory. The corpus/word/token counts reproduce independently of the output path or the new DACE files.

### Repository inventory

| Measure | Baseline |
| --- | ---: |
| Tracked files | 296 |
| All tracked bytes | 11,635,414 |
| Markdown files | 187 |
| Markdown bytes | 1,275,149 |
| Markdown words / literal tokens | 150,839 / 258,553 |
| Markdown body words / tokens | 139,332 / 225,796 |
| Mean / median Markdown bytes | 6,819 / 4,830 |
| Mean / median Markdown tokens | 1,383 / 934 |
| All tracked text tokens, including native evidence/code | 2,990,423 |
| Examples / authoring aids | 42 example files (20 Markdown); 20 template aids |
| Prior review artifacts / planning artifacts | 87 / 13 |

All-file totals include large native evidence payloads, the source ledger, JSON examples, code and derived catalog. They must not be reported as the amount an adopter or agent is required to consume.

| Ontology class | Markdown count | Literal tokens |
| --- | ---: | ---: |
| Authoritative | 150 | 137,426 |
| Planning | 12 | 21,489 |
| Reviews | 20 | 91,421 |
| Exploratory | 1 | 6,577 |
| Native ontology templates | 4 | 1,640 |

### Architecture, practice and governance balance

These exclusive **analytical path buckets** are reproducible heuristics in the script, not reclassification, new ontology fields or a verdict that each paragraph serves the same purpose. Layer 3 includes supporting examples/aids; Layer 4 includes both adopter governance and maintainer evidence.

| Conceptual layer | Markdown count | Literal tokens |
| --- | ---: | ---: |
| L1 overview/navigation | 2 | 3,478 |
| L2 architecture | 33 | 32,319 |
| L3 practices/support | 95 | 82,373 |
| L4 governance, including maintainer evidence | 57 | 140,383 |

Separating roles is more informative: architectural explanation **32,319** tokens; engineering guidance **45,108**; governance **19,764**; maintainer planning/research/evidence **119,487**; supporting examples/aids/tools/profile Markdown **38,397**; root/task navigation **3,478**. Maintainer material is **46.21%** of all Markdown tokens and already lies outside ordinary adopter routes. This supports making consumer entry clearer; it does not establish that the current consumer experience requires reading all governance or research.

The largest documents are maintainer source inventory (27,688 tokens), initial buildout plan (6,929), research findings (6,577), Simba study (6,206) and historical evolution (5,578). The largest authoritative Markdown is a worked example at 2,329 tokens; documentation task navigation is 1,930. Their size alone is not a reason to discard evidence or shrink useful architectural guidance. The complete per-file inventory and class/path identities are in the native record.

### Duplication and navigation observations

The normalized paragraph/list analysis identifies **41 repeated-text groups**, with **5,714 extra tokens** as a candidate upper bound (**2.21%** of literal Markdown). It excludes fenced code/headings/tables, normalizes whitespace for duplicate detection only, and retains original occurrence paths/body-relative lines. Some groups are reference lists or intentionally repeated constraints. This is neither approved deletion nor guaranteed savings.

The strongest repeated groups occur across 25 selected-supplement pages: a generic authority/operation constraint (960 extra tokens), generic scope wording (672), and generic non-goals (528). Other repeated constraints cover planning, adoption and contract/evidence caveats. The output also records exact repeated Constraints/Non-Goals sections. Preserve the distinction between useful local invariant reminders and boilerplate which can become a short owner reference.

There are 1,712 inline-link syntax occurrences and 889 metadata-related references across Markdown. These syntax counts are navigation signals, not observed clicks or a requirement to follow every link. Task routes already exist; DACE should improve them rather than invent navigation from scratch. The broad root/guide entry emphasizes collection/core/authority, while standalone practice adoption deserves a clearer short path.

| Semantic consolidation candidate | Actual boundary to preserve |
| --- | --- |
| Native ownership across portable type guidance and Python models/implementation pages | Portable semantic owner versus selected language organization; no reintroduced exploratory co-location exception. |
| Portable transactions, SQLAlchemy mapping, Protocol and fixture README | Ownership/uncertainty versus concrete lifecycle mechanics and tested example limits; retain rollback-only/read-only/external-wait caveats where needed. |
| Repeated supplement scope/authority/non-goals | Brief applicable scope stays local; shared general approval explanation remains with its owner. |
| Agentic glossary, composition, protocols, workflows and handoff routes | Distinct concepts and actual prerequisites remain explicit; overlap is an inspection candidate, not proof of competing authority. |
| Adoption explanations and binding aid | Accessible scope/core/deviation meaning versus maintainer history; R05 exposes a specific selected-standard prompt gap. |

No competing normative definition is declared solely from similarity. The concrete R01/R03/R04 contract/representation mismatches are separately supported by code observations; wider semantic consolidation requires the owning workstream's actual review.

### Eight static task reading sets

Each row has explicit essential/conditional paths, triggers, objectives and invariants in the native record. These are curated comparison candidates, not measured agent journeys or a new required manifest format. Counts include full documents/metadata. Local project contracts and actual repeated reads are **not supplied/measured** and must be added in real trials. Optional deeper exploration is not required and is unbounded; do not silently label every related link essential.

| Task | Essential documents | Essential tokens | With every listed conditional branch |
| --- | ---: | ---: | ---: |
| T01 — Philosophy / selective adoption versus core | 4 | 5,387 | 6,617 |
| T02 — Small application / external capability | 8 | 8,954 | 11,239 |
| T03 — Python domain feature | 7 | 7,645 | 9,110 |
| T04 — Persistence, selected identity / transactions | 5 | 6,865 | 9,650 |
| T05 — Local AI contract | 7 | 7,583 | 8,688 |
| T06 — Architectural review | 6 | 6,053 | 6,460 |
| T07 — Schema change / identity retention | 4 | 4,804 | 7,004 |
| T08 — Agentic workflow | 8 | 8,269 | 10,030 |

These costs suggest logical-first navigation, concise scope summaries and clearer independent-practice routes. They do not prove sufficiency or correctness. No fresh DACE agent trial has run; completion scores, observed cumulative reads and model usage are null. Existing WP13 observations retain their own tasks, pins and limits and are not relabeled as DACE baseline trials. The [execution proposal](../Planning/dace-execution-plan.md) freezes a matched trial protocol before any intervention and keeps quality separate from efficiency.

### Historical coverage and corrective findings

The unchanged ledger has **395** entries: **379 revised**, **11 excluded**, **5 split**. Earlier bounded authoring dispositions do not certify all runtime behavior or automatically activate optional historical guarantees. G0 preserves the following routing; it does not perform a new exhaustive source-body reconciliation or standards adoption:

| Findings | Current disposition / proposed next owner |
| --- | --- |
| H02–H08 | Pass A guidance and fixture implementation retained at the baseline pin; its later R findings remain explicit. |
| H01 | Existing state/projection/recovery explanations do not select a universal rebuildability default; DACE-04/09 assess preferred-default meaning and needed decisions. |
| H09 | Existing contract/adoption/automation guidance is present; optional reusable enforcement assets remain DACE-05/09 work. |
| H10 | Grounded planning/decomposition/intake/handoff material exists; selectable task-delivery methodology remains DACE-05/09 reconciliation. |
| H11 | Portable role/skill/protocol/workflow guidance and aids exist; detailed reusable asset recovery remains scoped DACE-05/09 work. |
| H12 | Verification/CI/evidence guidance exists; stronger shared QA/CI profiles are not silently selected and need DACE-05/09 decisions. |
| H13 | ORM/Alembic explanations and temporary demo exist; no blanket generated-migration policy is activated. DACE-05/09 assess selectable policy. |
| H14 | Broader engineering preferences must be distinguished from core requirements by DACE-05/09; no new default is activated here. |

[R01–R06](post-pass-a-independent-review.md) now have durable provenance, locations, rationale, proposed remediation and bounded local observations. R06 is precisely reproduced as a malformed native-ID → catalog freshness → undefined issue/p NameError. R02 demonstrates loss of the top-level unknown-outcome contract during close failure after a real temporary commit. Corrections are proposed in C01/C02/C03, with no production/source fix applied in G0.

### Actual checks and preservation

[Baseline checks](dace-assets/baseline-checks.json) ran in a new Git-archive snapshot of the exact source commit. All eight declared check/test/migration commands passed: documentation and catalog freshness, 395 source records, illustrative examples, adoption, **71 tooling tests**, **22 fixture tests**, and disposable migration. Exact interpreter/arguments/cwd/stdout/stderr/exit records are retained. This passing valid-input baseline coexists with the separately reproduced R defects; it does not close them.

The corrected working-tree planning/review artifacts passed the ordinary repository checks before handoff, recorded separately in [working checks](dace-assets/working-checks.json): 191 Markdown artifacts, source/examples/adoption/catalog checks and 71 tooling tests. Initial working document/adoption/catalog checks exposed skipped heading levels during draft conversion; the headings were corrected and the affected checks passed on rerun. The failed observations remain in the evidence. No catalog regeneration is required: all new Markdown is planning/reviews, so the active authoritative catalog is unchanged. No baseline authoritative document, tool, example, template, profile, source ledger or earlier review was edited. The original untracked DACE draft is the only supplied file corrected, under the explicit specification-edit authorization.

## Notes Or Findings

G0's factual inventory and proposed issue structure are ready for Craig's G1 review. The recommended next scope is design/analysis and approved fresh baseline trials, followed by authorized bounded corrections and the G2 logical-versus-physical decision. No live implementation assignment or backlog has been created. The local evidence package is author work; the preserved ChatGPT recap is independent-review provenance, not independent validation of these new DACE outputs.

Native `dace-g0-baseline-v1`, `dace-g0-preservation-v1` and `dace-g0-checks-v1` records are governed here. They respectively describe pinned file/count/task data; raw working/Git identities and original draft identity; and command subjects/outputs/limits. The utilities, source bytes and dependency versions make observations reviewable without requiring older source repositories. They introduce no new ontology axis, consumer profile or standards authority.

## Related Artifacts

- [Corrected master specification](../Planning/DACE-master-specification.md)
- [Proposed execution / issue structure](../Planning/dace-execution-plan.md)
- [Preserved independent findings](post-pass-a-independent-review.md)
- [Native counts and task sets](dace-assets/baseline.json)
- [Actual baseline commands](dace-assets/baseline-checks.json)
- [Original-file preservation](dace-assets/preservation.json)
- [Original supplied specification](dace-assets/original-master-specification.txt)
