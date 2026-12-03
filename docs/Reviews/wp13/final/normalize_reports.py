from pathlib import Path
import re
OUT=Path(__file__).resolve().parent
settings={
 'review.md':('craig-wp13-independent-final-technical-review','WP13 Final Independent Technical Review','Assesses integration of the approved standalone guide and completed trials with explicit evidence limits.','supplement.md','This independently assigned review examines the supplied approved guide and completed trial capsules. It records technical findings and evidence within the permitted input boundary; it does not grant architectural approval or publication authority.'),
 'supplement.md':('craig-wp13-independent-final-review-supplement','WP13 Independent Review Supplement','Assesses the supplied navigation delta and completed current-guide follow-up trials.','review.md','This bounded supplement extends the independent WP13 technical review to newly permitted inputs. The main review remains tied to its recorded source and cutoff; later evidence is assessed here without rewriting historical trial results.')
}
for name,(ident,title,summary,neighbor,context) in settings.items():
    path=OUT/name
    original=path.read_text(encoding='utf8')
    if original.startswith('---\n'):
        continue
    first,body=original.split('\n',1)
    assert first.startswith('# ')
    body=re.sub(r'^## ', '### ', body, flags=re.M).strip()
    metadata=f'''---
id: {ident}
title: {title}
summary: {summary}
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
- wp13
- independent-review
- evidence-limits
related:
- {neighbor}
supersedes: []
---

# {title}

## Context

{context}

## Content

'''
    end=f'''

## Notes Or Findings

The substantive judgments and scope limits above are the assigned reviewer's findings. This ontology normalization changes document shape only; it does not create additional reviewed scope, approval, execution or publication evidence. Generated scratch validation/test trees are excluded from deliverable evidence.

## Related Artifacts

- [{settings[neighbor][1]}]({neighbor})
- `commands.jsonl` retains substantive independent command executions.
- `reads.jsonl` and `parsed_reads.jsonl` distinguish requested text reads from programmatic inspection.
- `delivery-manifest.json` defines top-level evidence and scratch exclusions.
'''
    path.write_text(metadata+body+end,encoding='utf8',newline='\n')
    print('Normalized',path)
