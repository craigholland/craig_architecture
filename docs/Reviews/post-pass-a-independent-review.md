---
id: craig-architecture-post-pass-a-independent-review
title: Preserved Post-Pass-A Independent Review Findings
summary: Preserve ChatGPT's R01 through R06 findings with recovered provenance, current locations, bounded reproductions and proposed remediation.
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
- independent-review
- corrective-findings
related:
- ../Planning/DACE-master-specification.md
- ../Planning/dace-execution-plan.md
- dace-01-baseline.md
- dace-assets/findings-evidence.json
- dace-assets/reproduce_findings.py
- lighthouse-source-reconciliation.md
supersedes: []
---

# Preserved Post-Pass-A Independent Review Findings

## Context

Craig identified these as findings from ChatGPT's independent post-Pass-A review on December 3, 2026, originally held in the conversation [Review Craig Architecture Repository](https://chatgpt.com/c/6b108fb0-3f20-83e8-8447-f6dfe0b4adc5). Codex recovered the later finding recap from that conversation, turn `8b39f360-3fa0-43ac-8404-6b4378b31338`, assistant message `86f9d5d6-c653-4361-86b7-39f080d9a44b`. The relevant recovered excerpt is retained in [evidence](dace-assets/findings-evidence.json). The full verbatim original review, its original severity assignments and exact original execution record were not available in the returned conversation pages; they are not invented here.

This is an additive preservation artifact requested by Craig. ChatGPT is the reported independent reviewer; Codex is the recorder and current reproduction author. Fresh observations below use main `210a98b3eb50a3675b4005881c3825835dcdc905`, whose implementation tree matches Pass A `680688466ede55a254e07930c24e31395cd8ed7a`. Prior reviews retain their exact subjects and statements. No corrective patch, new independent review appointment or normative decision is implied.

## Content

### Findings and bounded remediation

Severity here is **Codex's G0 triage recommendation**, not an attribution of an unavailable original severity. P1 means resolve before dependent migration/verification or trustworthy-example claims; P2 means bounded contract/documentation correction before the affected adoption/fixture outcome is accepted. These are proposed priorities, not a new repository severity policy.

| ID | Finding and current source location | Rationale and observed evidence | Recommended remediation / sequencing |
| --- | --- | --- | --- |
| R01 / P2 | [MemoryStore.save](../../examples/python/src/guide_fixture/adapters.py#L34), [RequestStore](../../examples/python/src/guide_fixture/contracts/requests.py#L9), [RequestRow](../../examples/python/src/guide_fixture/orm.py#L22) | The capability mentions separate business-reference uniqueness, while the memory implementation accepts two different UUID records with the same reference; SQL storage rejects that combination. A structural Protocol and a disclaimer about multi-repository atomicity do not resolve this behavioral substitution ambiguity. Current probe observes two saved rows. | DACE-C01: define the capability's actual uniqueness guarantee, align the memory adapter with the selected contract or explicitly separate capability guarantees without weakening the selected record standard. Add duplicate-reference allowed/rejected cases appropriate to that choice; preserve UUIDs and repeated-operation semantics. |
| R02 / P1 | [Transaction setup and completion](../../examples/python/src/guide_fixture/transactions.py#L71) and [outer cleanup](../../examples/python/src/guide_fixture/transactions.py#L127) | Setup/cleanup paths lack failure-injection coverage. Fresh probe actually commits, injects a lost acknowledgement and then a close failure. The raised OperationalError supersedes the outcome-unknown PersistenceFailure; the latter remains only in exception context. The committed row is present. Consumers catching the documented application failure lose the top-level unknown-outcome contract. | DACE-C01: preserve primary failure/uncertainty across rollback/close/reset failures; translate infrastructure errors coherently; release/invalidate resources appropriately. Add setup, rollback, close and read-only-reset failure injection, including combined commit/cleanup failure. Do not treat cleanup failure as proof of rollback or add blind retries. Resolve before relying on the fixture as a failure-contract example. |
| R03 / P2 | [Native Request/RequestNote validation](../../examples/python/src/guide_fixture/domain/requests.py#L20), [ORM string mappings](../../examples/python/src/guide_fixture/orm.py#L22) | Native construction accepts reference length 81 and note length 201, while mappings declare lengths 80 and 200. This creates an undocumented representation/validation boundary. SQLite does not establish enforcement of VARCHAR lengths on other engines, so a passing SQLite save cannot prove portability. | DACE-C01: decide which constraints are domain requirements and which are storage boundaries; document/map/enforce them at the appropriate owner. Add exact-boundary/over-boundary cases and honest dialect limits. Avoid silently making an arbitrary column length a shared architectural rule. |
| R04 / P2 | [SqlAlchemyRequestStore.load](../../examples/python/src/guide_fixture/repositories.py#L51) | A persisted `status='unexpected'` reaches `RequestStatus(row.status)` and raises native ValueError. The adapter catches SQLAlchemyError only, so corrupted stored state leaks outside the documented persistence failure contract. Current temporary SQLite probe reproduces ValueError. | DACE-C01: map invalid stored representation into the declared domain-owned persistence/application failure at the adapter boundary with safe diagnostic context; do not silently coerce to a valid state or broadly swallow application rejections. Add corrupt-row and ordinary native-validation regressions. |
| R05 / P2 | [Project Architecture Binding Aid](../../templates/project-binding.md), baseline lines 35–41 | The generic aid names selected supplements but does not explicitly prompt separately selected engineering standards, IDs/revisions, covered record/source scope, genuine prerequisites and gaps/deviations. This omission makes the new selection boundaries less discoverable; it is not a runtime defect or a prohibition on other binding formats. | DACE-C03: add concise optional prompts for explicit practice/standard selection and scope; retain the existing ontology, proportional records and core distinction. No new mandatory binding schema. Complete before accepting the modular-adoption experience. |
| R06 / P1 | [catalog() invalid-ID branch](../../tools/doclib.py#L153), [validate() native metadata](../../tools/doclib.py#L188), [catalog freshness](../../tools/doclib.py#L304) | The invalid native template-ID branch invokes `issue(p, ...)`, but neither name exists in catalog's scope. validate() does not reject the malformed ID before catalog generation. A minimal malformed native template plus an existing catalog produces an uncaught NameError instead of a controlled diagnostic. Exact reproduction follows. | DACE-C02: validate native template IDs in the actual validator scope, remove the misplaced branch or give catalog an explicit error contract, and test malformed/missing/wrong-type IDs through relevant CLI/library paths. Preserve read-only check behavior and no output on failed generation. Resolve before dependent migration-validation claims. |

### R06 exact reproduction and failure mechanism

The evidence utility writes these two files in a new temporary directory, never in the source tree:

```yaml
# bad-template.md
---
template_id: invalid-template-id
template_kind: metadata
template_version: 1.0.0
status: active
supersedes: []
---
# Invalid native identity
```

`catalog.json` contains `{}` followed by a newline. Execute from the repository root using the documented environment:

```text
.venv/Scripts/python.exe tools/docs.py check --root NEW_TEMPORARY_DIRECTORY
```

Observed: exit 1 with a traceback through `validate()` → `catalog_text()` → `catalog()` ending at `issue(p, "invalid native template ID")` and `NameError: name 'issue' is not defined`. `issue` is local to validate; `p` is also unavailable in catalog. Python fails resolving issue first. The ID uses hyphens, which violate the native template ID's `[a-z][a-z0-9_]*` convention.

The existing catalog is essential to this particular check-path reproduction: with no catalog file, the `not path.exists() or ...` expression short-circuits and reports a stale/missing catalog without calling catalog_text. The first probe omitted it and therefore did not reproduce the defect; that observation is retained separately in the evidence. The corrected probe supplies the existing file and reproduces NameError. The ordinary valid repository suite can pass while this malformed-input path remains defective.

To reproduce all bounded observations with the already installed optional fixture dependencies:

```text
.venv/Scripts/python.exe docs/Reviews/dace-assets/reproduce_findings.py --root . --output NEW_EVIDENCE_JSON
```

Inspect the utility before running it. It creates only disposable local SQLite resources and temporary malformed-input files, then writes the explicit output. It does not repair implementation, modify tracked source or contact a provider. The evidence records exact command/environment and source identities.

## Notes Or Findings

R01–R06 remain open corrective findings, with proposed DACE-C01/C02/C03 issues in the execution plan. G0 authorizes preservation, inspection and bounded reproductions, not those fixes. Proposed remediation must preserve existing approved standards; a change in normative meaning must follow its actual authority owner. A passing ordinary test suite does not close these findings.

Fresh probes are author evidence on temporary Windows/SQLite resources, not ChatGPT's original execution or proof of production dialect, concurrency, distributed behavior or exhaustive cleanup safety. Locations use baseline line numbers; the source commit and hashes govern reproducibility if current paths later change. Preserve this artifact additively and use a migration map rather than rewriting its subject.

Native `dace-post-pass-a-findings-v1` evidence is governed here: recovered conversation identifiers/excerpt, original versus current evidence limits, pinned reproduction subject, executable/environment/commands, initial negative probe, final observations and per-source hashes. These fields record evidence, not ontology extensions or approval.

## Related Artifacts

- [Master specification](../Planning/DACE-master-specification.md)
- [Proposed execution](../Planning/dace-execution-plan.md)
- [Baseline](dace-01-baseline.md)
- [Finding evidence](dace-assets/findings-evidence.json)
- [Reproduction utility](dace-assets/reproduce_findings.py)
- [Earlier Pass A assessment](lighthouse-source-reconciliation.md)
