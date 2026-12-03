---
id: craig-architecture-dace-11b-preparation
title: DACE-11B Frozen Final-Trial Preparation
summary: Records the immutable guide and exact initial capsules prepared for later independently dispatched trials.
doc_class: reviews
template_refs:
  metadata: base_metadata@1.0.0
  content: general_content@1.0.0
status: active
created: 2026-12-03
last_reviewed: 2026-12-03
owners: [craig-holland]
tags: [dace, trials, preparation]
related:
- dace-11a-baseline-trials.md
- ../Planning/dace-comparison-addendum.md
- dace-assets/dace-11b-preparation.json
supersedes: []
---

# DACE-11B Frozen Final-Trial Preparation

## Context

[Issue #17 preparation](https://github.com/craigholland/craig_architecture/issues/17#issuecomment-7394160428) only. Freeze the final guide at merged `f4a75ba29d4c95b732707593c40e323d1f3237c4`, tree `c17fe59cb639197600cd560defabfd0c5c4a489b`, identical to reviewed PR #31 head `79b439a64b8918dcfce3fed875d157e77c476417`. Original seed/protocol commit is `f86531e184baa7b14d6708de3238cb1e68bc84b5`; do not substitute the merged baseline submissions for its initial bytes.

## Content

- **Inputs and custody.** The [preparation driver](dace-assets/prepare_final_trials.py) reads pinned Git blobs, checks their SHA-256 values, and invokes the old writer only inside new redirected temporary locations. It verifies the reproduced protocol and every original capsule file against the frozen fixture manifest, including 183 original guide files per task. The original checkout, writer/collector, baseline manifests, traces, scores, rubric and submissions are not modified.
- **Eight clean capsules.** On KEVEN the new local preparation root is `%LOCALAPPDATA%/CraigArchitecture/trials/dace11b-prep`. `pristine/T01` through `pristine/T08` hold protected-by-procedure original copies, not execution directories. `capsules/T01` through `capsules/T08` are separate working directories, each with identical original TASK/project/reader bytes, its own 188-file copy of the verified final export (187 manifest entries plus the manifest itself), an empty `output/` and a zero-byte `reads.jsonl`. No prior submissions, rubric, answer keys, scores or shared checkout are included. Provide only the corresponding working capsule to each later authorized actor.
- **Frozen evidence.** The [preparation manifest](dace-assets/dace-11b-preparation.json) records the final guide inventories and hashes, per-task pristine non-guide rows, and original invocation and measurement settings. The [pristine input archive](dace-assets/dace-11b-pristine-inputs.zip) copies only the 32 frozen task/project/reader files, never the guide, results or scores. Its SHA-256 is recorded in the manifest. These review artifacts stay outside both the consumer export and actor capsules.

## Notes Or Findings

On Windows/KEVEN, the frozen interpreter is Python 3.14.2 with tiktoken 0.12.0 and the cached `o200k_base` table; the table was initialized offline without invoking the reader. Every reader copy matches the frozen SHA-256 in the manifest. From an isolated checkout with access to the exact seed ref and final merge, preparation is reproducible with `python -B docs/Reviews/dace-assets/prepare_final_trials.py --output NEW_LOCAL_DIRECTORY`, using the declared documentation tool environment. The driver uses the existing export/verify entry points, redirects the old script, and removes disposable staging while retaining the two capsule trees.

Later dispatch must use `fork_turns=none`, inherited model and reasoning, one attempt per task and no extra quota. Logical confinement is not an OS sandbox; exact backend subversion is unexposed. Keep the actual frozen reader invocation and project-side permissions. Count real listing/read emissions, including repeats. Count initial task/project inputs from the pristine copy, not from later edits. Final raw traces and results belong separately from derived scoring; do not import baseline event numbers, timing assumptions or T07's damaged-trace reconstruction into final observations. Retain T07's baseline uncertainty when comparing paired bounds under the accepted policy.

This freezes inputs for independent preparation review, not an execution release, trial result, score, efficiency claim, version or production evidence. **No actors started.** Codex controls any subsequent actor dispatch and collection handoff.

## Related Artifacts

- [Active scope](https://github.com/craigholland/craig_architecture/issues/17#issuecomment-7394160428)
- [Frozen baseline protocol](dace-assets/dace-11a-protocol.json)
- [Accepted comparison and limits](../Planning/dace-comparison-addendum.md)
