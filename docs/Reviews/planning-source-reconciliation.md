---
id: craig-architecture-planning-source-reconciliation
title: Grounded Planning Source Reconciliation
summary: Records planning uptake, qualified source reading/routing, class-region checker
  repair, and author verification.
doc_class: reviews
template_refs:
  metadata: base_metadata@1.0.0
  content: general_content@1.0.0
status: active
created: '2026-12-02'
last_reviewed: '2026-12-02'
owners:
- craig-holland
tags:
- planning
- source-reconciliation
- author-verification
related:
- ../Authoritative/Canon/Planning/README.md
- ../Planning/initial-release-source-disposition.json
- planning-source-inputs.json
- planning-observations.json
- planning-check-inputs.json
- ../Planning/buildout-status.md
supersedes: []
---

# Grounded Planning Source Reconciliation

## Context

Author assessment of WP08 based on `6fb6667ed014cce11166f79b18d9110e502c403a`. That portable agentic-development commit was pushed to `origin/main` under Craig's explicit authorization and verified against the remote before this increment. This following work is authored and checked locally. No independent reviewer, subagent, live application, or agent adherence trial is claimed.

The architecture, local-contract, and contributor-authority owners govern planning guidance. Historical names/comparisons remain maintainer evidence. Source instructions/status labels/configuration grant no authority here; no source workflow, generator, bootstrap prompt, or operational command was executed or installed.

## Content

### Delivered scope and reconciliation decisions

Eight focused guides cover intent/readiness, objective-to-surface discovery, architecture assessment, coherent dependency-aware decomposition, task contracts/intake, code-shape/hotspot review, and assembled review/handoff, with a short route index. Three optional content aids support intake, discovery/assessment, and worker-ready tasks. One complete fictional equipment-reservation change supplies its baseline, relevant inspections/exclusions, explicit local decision, owner/reuse direction, sequential slices, acceptance/negative paths, integration mismatch/repair, contract reconciliation, and truthful handoff.

The core and existing discipline owners retain requirement authority. These are practical explanations and selectable methods, not a new universal work hierarchy or schema. Exact normalized assessment registries/fields and typed per-level rejection remain under the draft AG1/profile choice. Existing state, authority and agentic candidates remain unchanged and unapproved.

1. **Readiness and authority:** distinguish exploratory input, proposed planning, actual approval, and executable assignment. Make unresolved choices concrete; hold dependent work, retain existing authorization, and continue independent covered work. Small work needs no release scaffold; a scaffold alone is not readiness.
2. **Grounding:** derive domain/objective terms, inspect actual requirements/contracts/code/consumers/configuration/tests/generated owners and existing assignments where relevant, explain exclusions and confidence, and connect findings to proposed work. A generic architecture assertion is insufficient. Absence of a needed owner is a finding to justify, not permission to invent duplicate state.
3. **Technical direction:** explain reusable/modified/extended surfaces, new-object rationale, forbidden duplicate abstractions, contracts, evidence, integration, and decisions. Reference exact existing public boundaries where useful; avoid dictating every private implementation choice. Product-to-architecture-to-task detail grows with the next decision's resolution.
4. **Decomposition:** preserve meaningful outcomes, shared base/dependencies, usable capacity, overlap/hotspot handling and parent integration. Numeric differences across sources become optional reviewability prompts. Fixed single-lane policy, release/epic/story/task counts, branch ladders and mandatory slice PRs are project selections. A coherent small task may cross bounded surfaces under its actual assignment.
5. **Worker intake:** distinguish an initial context intake from a lighter current-state check for subsequent covered tasks. Clarify stale/conflicting material inputs without redundant permission for compatible details. A current mission/backlog/history is not standing authorization. Runtime assets remain projections.
6. **Assembled proof/handoff:** inspect the full task and relevant periphery, not only the last slice; verify actual boundary compatibility; classify later deltas; reconcile contract sections as current truth and keep gaps honest. Handoff is distinct from accepted intake, independent review, merge, and publication. Exact deterministic evidence/finalization and provider gates remain WP09/WP10.

### Bounded source inspection

The [witness](planning-source-inputs.json), native schema `craig-architecture-planning-source-inputs-v1`, records 87 Git-pinned references: 73 Old Coots, 12 Context Atlas, one MAE and one Koios. They represent 82 distinct blobs and 658,181 unique raw bytes. Every pinned tree membership/blob/byte count/SHA-256 was verified. Raw fingerprints retain BOM/line endings; normalized comparison removes UTF-8 BOM and uses LF. Original source checkouts remain read-only.

| Family | References | Reading and scope |
| --- | --- | --- |
| Planning foundations | 3 | Complete Old Coots body, complete Context Atlas delta, and complete Koios text. |
| Planning/change/integration skills | 7 | Complete bodies including heuristics, methods, evidence, escalation and guardrails; equivalent counterpart text/delta reused. The full engineering architecture decomposition note was read. |
| Capacity and planning/execution protocols | 8 | Prior complete substantive-body reading reused at verified identical pins; current guidance completes bounded WP08 treatment. |
| Agentic indexes/composition models | 7 | Prior complete indexes/models or selected contract sections reused. Long contract descriptions retain their earlier inspection limits and pending owners. |
| Cross-discipline architecture/AI guidance | 5 | Prior full architecture/local-contract reading reused at verified pins; current decomposition/operational excerpts read. Other existing package decisions remain pending. |
| Native planning/worker/backend recipes | 3 | Complete raw text read and read-only safe YAML parse attempted. No recipe execution or schema engine. |
| Detailed planner/templates/worker bindings | 3 | Complete bodies read. Exact fields, single-lane rules, branch/gate/evidence/runtime mechanics are distinguished from portable meaning. |
| Common worker/packet contracts | 2 | Complete bodies read; stack/provider/QA details explicitly routed. |
| Current-mission examples | 2 | Complete bodies read. Current assignment versus history/unassigned future work retained; exact Auth product history/backlog intentionally not republished. |
| QA/Coordinator bridge | 3 | Headings plus Purpose and Authority Boundary where present; full detailed bodies remain pending WP09/WP10. |
| Other project/runtime bindings | 44 | Path/type/heading routing only. Full role/mode/runtime/configuration/manifest bodies are not claimed read in this increment; retain explicit pending packages. |

All 87 selected WP08 portions have evidence-backed treatment: 40 covered at the recorded scope and 47 routed. No selected WP08 portion remains pending. Eleven additional whole-source records close as revised. Across 390 records, totals are **111 revised, two excluded and 277 unassessed**. All immutable provenance, source membership/comparison fields and prior non-WP08 assessments are preserved. Added pending routes retain detailed QA/CI/finalization, repository/provider, supplement/runtime and profile/schema work. Coverage does not approve a standard or certify an implementation.

The [observation record](planning-observations.json), native schema `craig-architecture-planning-observations-v1`, retains source parse observations and author scope/checker evidence. Of three raw recipes, worker syntax parses; release-planning fails at line 86 and backend implementation at line 143 on unquoted leading backticks. Sources were not repaired or executed. Syntax success is not duplicate-key, JSON Schema, reference, workflow-semantic, live-runtime, or enforcement proof.

### Checker correction

The initial catalog attempt rejected all eight new `docs/Authoritative/Canon/Planning` guides as a folder/class disagreement. The checker incorrectly treated every nested occurrence of a class-like word as another class region. The approved plan explicitly places authoritative planning guidance there, and the ontology is semantic rather than a repeated folder-name rule.

The repository placement binding now makes immediate `docs/<class>` regions explicit. `doclib.py` enforces the class for that governing region while leaving deeper topic names within it. Native ontology/template semantics are unchanged. Two meaningful regressions cover accepted authoritative topics named Planning/Reviews/Exploratory/Releases and continued rejection of authoritative documents in actual lower-trust regions, including a nested Authoritative folder. This fixes topic navigation without weakening class/body/metadata/approval boundaries.

### Author verification

Environment: Python `3.14.2` in the isolated environment, PyYAML `6.0.4`. Repository commands used `.venv/Scripts/python.exe`; temporary Unicode source/audit helpers used UTF-8 mode.

| Executed author check | Result |
| --- | --- |
| `tools/docs.py catalog` and `catalog --check` | Current navigation generated; freshness PASS. Catalog and the edited checker source use LF before fingerprints/staging. |
| `tools/docs.py check` | PASS; 124 Markdown artifacts including four native ontology templates. |
| `tools/docs.py sources` | PASS; 111 revised, two excluded, 277 unassessed. All 87 selected WP08 portions have bounded covered/routed evidence. |
| `-m unittest discover -s tools -p "test_*.py"` | PASS; 41 tests, including two added regressions for accepted nested topic names and continued rejection of wrong actual class regions. |
| Controlled separate-copy old checker | Expected rejection reproduced: exit 1 with eight `folder/class disagreement: Planning` diagnostics. |
| Controlled separate-copy restored checker | Exit 0; all 124 artifacts pass. Source/tool hashes and affected topic input hashes recorded. |
| Source integrity | PASS; 87 pinned tree memberships, blob identities, byte counts and SHA-256 fingerprints, representing 82 distinct blobs. |
| Provenance/coverage preservation | PASS; all 390 source identities/pins/source membership/comparison fields and pre-existing non-WP08 assessments retained. Exactly 87 selected rows changed. |
| Prior evidence and unaffected tools | PASS; 25 prior evidence/unmodified tool files remain outside the diff and match committed content after LF normalization. Five older evidence checkout files differ only in line endings and were not rewritten. |
| Reader independence | PASS; 21 affected authoritative reader artifacts have no historical source names, research dependencies, external links, or absolute paths. Full local reference checks also pass. |
| Contract scope review | Author mapped all 152 candidate paths to root/docs/tools contracts and reviewed their declared responsibility coverage. Contract hashes/chains are recorded; this is not automatic glob or semantic conformance proof. |
| Separate-copy validation | Document, source-ledger and catalog-freshness checks PASS on a 152-file copy without adjacent original source checkouts. |
| Primary inputs | PASS; 150 primary raw-byte fingerprints match working and copied files. This assessment and the manifest are excluded to avoid self-reference. |
| Git whitespace | PASS for the staged 30-file increment, including new files. |

The [observation record](planning-observations.json) binds the actual source parse outcomes, controlled-copy checker results, scope mapping, reader paths, source/preservation counts, tool/input hashes, environment and line-ending qualification. Probe copies contained provisional native evidence bodies; the Markdown check does not interpret those JSON bodies. The final primary manifest binds the final observation record separately. These evidence shapes are governed by this assessment, not adopter schemas or ontology axes.

The separate copy includes maintained repository material and maintainer records. It is not yet a published consumer profile or a research-free independent adherence trial. No source recipe, materializer, hosted CI workflow, provider configuration, live application, or agent workflow was executed. The worked example was inspected for locally supplied assumptions/policy, grounded owner choices, bounded sequential execution, meaningful negative/failure paths, assembled mismatch repair, and honest handoff. Its expected outcomes are not test results.

The [checked-input manifest](planning-check-inputs.json), native schema `craig-architecture-checked-inputs-v1`, records primary raw bytes at the stated base revision. Final structural checks include this assessment and its links. Earlier evidence/manifests retain their original checked scope; line-ending conversion can change raw hashes without changing meaning. A structural pass does not supply independent review or architectural approval.

## Notes Or Findings

WP08 explanatory guidance, optional aids and complete illustrative change are implemented, with scoped source coverage and explicit detailed routing. The example is reasoned documentation, not actual application execution or independent acceptance. Detailed verification/CI, repository operations, supplements and adoption work remain with WP09–WP12; independent integrated review and all six adherence scenarios remain WP13. No new normative schema, hosted CI, worker roster, runtime generator, or provider action is installed.

## Related Artifacts

- [Planning routes](../Authoritative/Canon/Planning/README.md)
- [Source ledger](../Planning/initial-release-source-disposition.json)
- [Source witness](planning-source-inputs.json)
- [Observations](planning-observations.json)
- [Checked inputs](planning-check-inputs.json)
- [Work status](../Planning/buildout-status.md)
