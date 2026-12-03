"""Measure an immutable Git tree for DACE; never edit the source checkout.

This one-off maintainer evidence utility is not a consumer tool or manifest
resolver. Run in a disposable environment with tiktoken==0.12.0 and PyYAML==6.0.4.
It writes only --output. Counts describe supplied text, not model-billed usage.
"""

import argparse
from collections import Counter, defaultdict
import hashlib
import importlib.metadata
import json
from pathlib import Path
import platform
import re
import statistics
import subprocess
import sys

import tiktoken
import yaml

CANON = 'docs/Authoritative/Canon/'
ARCH = CANON + 'Architecture/'
DOMAIN = CANON + 'DomainModeling/'
PERSIST = CANON + 'Persistence/'
PYTHON = CANON + 'Supplements/Python/'
AI = CANON + 'AgenticDevelopment/'
LOCAL = ARCH + 'LocalContracts/'
VERIFY = CANON + 'Verification/'
CORE = 'docs/Authoritative/Identity/core-profile-obligations.md'
TASKS = [
    ('T01', 'Understand the philosophy and distinguish practice adoption from core conformance',
     ['README.md','docs/README.md',ARCH+'principles.md',CANON+'Adoption/profiles-and-obligations.md'],
     [CORE], ['Formal core conformance requested'], ['Distinguish independent practice adoption from formal core conformance; preserve inward ownership without a universal model hierarchy.']),
    ('T02', 'Design a small application and a replaceable external capability',
     ['docs/README.md',ARCH+'README.md',ARCH+'principles.md',ARCH+'boundaries-and-composition.md',ARCH+'components-and-contracts.md',DOMAIN+'README.md',DOMAIN+'language-and-contexts.md','templates/component-contract-map.md'],
     [CORE,PERSIST+'README.md'], ['Formal adoption; persistent state in the application'], ['Native rules remain inward; outer composition injects capabilities; actual invariants and failure cases are explicit; no speculative layers.']),
    ('T03', 'Implement a Python domain feature under the selected Python standard',
     ['docs/README.md',PYTHON+'README.md',PYTHON+'implementation-standard.md',PYTHON+'models-wiring-and-tests.md',PYTHON+'packages-and-contracts.md',DOMAIN+'semantic-type-ownership.md',DOMAIN+'behavior-and-construction.md'],
     ['examples/python/README.md'], ['Use the optional runnable fixture'], ['Domain owns native concepts/errors; consuming application owns Protocols; absolute imports and meaningful docs; no packaging workaround.']),
    ('T04', 'Design a persistence adapter with selected identity and shared transaction rules',
     ['docs/README.md',PERSIST+'README.md',PERSIST+'storage-contracts.md',PERSIST+'record-identity-standard.md',PERSIST+'transactions-and-concurrency.md'],
     [PYTHON+'orm-and-migrations.md','examples/python/README.md'], ['SQLAlchemy selected; fixture used'], ['Application UUIDv4 identity is retained; relationship identities independent; shared repositories do not commit; end reads before external waits; unknown outcomes remain unknown.']),
    ('T05', 'Establish a coherent local AI contract without selecting a whole architecture',
     ['docs/README.md',LOCAL+'README.md',LOCAL+'local-contracts.md',LOCAL+'scope-and-discovery.md',LOCAL+'reconciliation-and-authority.md',LOCAL+'verification-and-trust.md','templates/local-contract.md'],
     [LOCAL+'adoption-and-automation.md'], ['Automation or local enforcement selected'], ['Coherent parent/child scope, actual owners and dependencies; runnable checks with honest evidence; no accidental enforcement/Hexagonal Architecture requirement.']),
    ('T06', 'Review a multi-boundary architectural change and report proof limits',
     ['docs/README.md',ARCH+'evolution-and-reviewability.md',CANON+'Planning/architecture-assessment.md',CANON+'Planning/assembled-review-and-handoff.md',VERIFY+'scope-and-negative-paths.md',VERIFY+'independent-review-and-findings.md'],
     ['templates/review-record.md'], ['A durable review record is useful'], ['Trace actual owners/callers/failures; inspect assembled result; preserve authority and distinguish author checks from independent review.']),
    ('T07', 'Plan a database schema change preserving existing selected UUID identities',
     ['docs/README.md',PERSIST+'schema-evolution.md',PERSIST+'record-identity-standard.md','templates/schema-change-plan.md'],
     [PYTHON+'orm-and-migrations.md',PERSIST+'recovery-and-verification.md'], ['SQLAlchemy/Alembic selected; recovery promise present'], ['Preserve existing UUIDs, reader/writer compatibility and actual execution authority; generated operations do not prove semantic intent.']),
    ('T08', 'Design an agentic workflow with bounded authority and handoff',
     ['docs/README.md',AI+'README.md',AI+'contributor-authority.md',AI+'composition-and-capabilities.md',AI+'protocols.md',AI+'workflows.md',AI+'delegation-handoff-and-escalation.md','templates/agent-workflow.md'],
     [AI+'bindings-and-materialization.md',AI+'capacity-and-coordination.md'], ['A concrete runtime mapping is selected; capacity coordination is needed'], ['Owner/accountability differs from execution; delegation is scoped; no role roster/runtime imposed; handoff carries actual subject, limits and next actor.']),
]


def git(root, *args):
    return subprocess.check_output(['git', '-C', str(root), *args])


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def classify(path):
    """Assign exclusive analytical buckets, not new metadata or authority."""
    if path in ('README.md','docs/README.md'):
        return 'L1 overview/navigation', 'navigation'
    if path.startswith(('examples/','templates/','profiles/','tools/')):
        return ('L4 governance' if path.startswith('profiles/') else 'L3 practices/support'), 'supporting'
    if path.startswith((ARCH,DOMAIN,PERSIST,CANON+'IdentityAndAuthority/')) and not path.startswith(LOCAL):
        return 'L2 architecture', 'architecture'
    if path.startswith((CANON+'Adoption/',CANON+'Ontology/','docs/Authoritative/Identity/')):
        return 'L4 governance', 'governance'
    if path.startswith(CANON):
        return 'L3 practices/support', 'engineering'
    if path.startswith(('docs/Planning/','docs/Reviews/','docs/studies/','studies/')):
        return 'L4 governance', 'maintainer planning/research/evidence'
    return 'L4 governance', 'governance'


def paragraphs(body):
    """Return prose paragraphs outside fences/headings/tables, with source lines."""
    opened, current, start = None, [], 1
    for number, line in enumerate(body.splitlines() + [''], 1):
        fence = re.match(r'^ {0,3}(`{3,}|~{3,})(.*)$', line)
        if fence:
            if opened is None:
                opened = (fence[1][0], len(fence[1]))
            elif opened[0] == fence[1][0] and len(fence[1]) >= opened[1] and not fence[2].strip():
                opened = None
            line = ''
        if opened is not None or line.startswith(('#','|')):
            line = ''
        if line.strip():
            if not current:
                start = number
            current.append(line.strip())
        elif current:
            value = re.sub(r'\s+', ' ', ' '.join(current)).strip()
            if len(value) >= 70:
                yield value, start
            current = []


def main():
    """Read pinned Git blobs and write a reproducible inventory/reading estimate."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, required=True)
    parser.add_argument('--revision', required=True)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    if not re.fullmatch(r'[0-9a-f]{40}', args.revision):
        parser.error('revision must be a full commit')
    encoding = tiktoken.get_encoding('o200k_base')
    def tokens(value):
        return len(encoding.encode(value, disallowed_special=()))
    def words(value):
        return len(re.findall(r"\b\w+(?:[-']\w+)*\b", value))
    rows, repeated, sections = [], defaultdict(list), defaultdict(list)
    for entry in git(args.root,'ls-tree','-rz','-r',args.revision).split(b'\0'):
        if not entry:
            continue
        header, name = entry.split(b'\t',1)
        mode, kind, blob = header.decode().split()
        name = name.decode('utf-8')
        assert kind == 'blob' and mode != '120000', 'Unexpected submodule/symlink: '+name
        raw = git(args.root,'cat-file','blob',blob)
        row = dict(path=name,git_blob=blob,bytes=len(raw),sha256=sha(raw),is_markdown=name.endswith('.md'))
        row['layer'], row['content_role'] = classify(name)
        try:
            text = raw.decode('utf-8-sig').replace('\r\n','\n')
        except UnicodeDecodeError:
            row['text'] = False
            rows.append(row)
            continue
        row.update(text=True,words=words(text),tokens=tokens(text))
        if row['is_markdown']:
            match = re.match(r'\A---\n(.*?)\n---(?:\n|$)',text,re.S)
            meta = yaml.safe_load(match[1]) if match else {}
            body = text[match.end():] if match else text
            row.update(doc_class=meta.get('doc_class','native-template' if 'template_id' in meta else 'unclassified'),id=meta.get('id',meta.get('template_id')),body_words=words(body),body_tokens=tokens(body),metadata_tokens=tokens(match[0]) if match else 0,inline_link_syntax_count=len(re.findall(r'\]\(',body)),heading_count=len(re.findall(r'^#{1,6} ',body,re.M)),metadata_related_count=len(meta.get('related',[])))
            for value, line in paragraphs(body):
                repeated[value].append(dict(path=name,body_line=line))
            for title, content in re.findall(r'(?ms)^## (Constraints|Non-Goals)\n(.*?)(?=^## |\Z)',body):
                normalized = re.sub(r'\s+',' ',content).strip()
                if normalized:
                    sections[(title,normalized)].append(name)
        rows.append(row)
    markdown = [r for r in rows if r['is_markdown']]
    by_path = {r['path']:r for r in rows}
    def aggregate(selected):
        return dict(files=len(selected),bytes=sum(r['bytes'] for r in selected),words=sum(r.get('words',0) for r in selected),tokens=sum(r.get('tokens',0) for r in selected),body_words=sum(r.get('body_words',0) for r in selected),body_tokens=sum(r.get('body_tokens',0) for r in selected))
    def grouping(key):
        return {value:aggregate([r for r in markdown if r[key]==value]) for value in sorted({r[key] for r in markdown})}
    duplicates = [dict(text=value,occurrences=refs,extra_occurrences=len(refs)-1,tokens_per_occurrence=tokens(value),extra_tokens_upper_bound=(len(refs)-1)*tokens(value)) for value,refs in repeated.items() if len(refs)>1]
    duplicates.sort(key=lambda r:r['extra_tokens_upper_bound'],reverse=True)
    task_rows = []
    for ident,objective,essential,conditional,triggers,invariants in TASKS:
        assert set(essential+conditional) <= by_path.keys(), set(essential+conditional)-by_path.keys()
        essential = list(dict.fromkeys(essential))
        conditional = [p for p in dict.fromkeys(conditional) if p not in essential]
        task_rows.append(dict(id=ident,objective=objective,essential=essential,conditional=conditional,conditional_triggers=triggers,essential_counts=aggregate([by_path[p] for p in essential]),with_all_listed_conditions_counts=aggregate([by_path[p] for p in essential+conditional]),invariants=invariants,local_project_contracts='Not supplied in G0; must be read/measured in actual trials. No claim these static routes complete an implementation assignment.',observed_cumulative_reads=None,agent_outcome=None))
    ledger = json.loads(git(args.root,'show',args.revision+':docs/Planning/initial-release-source-disposition.json'))
    result = dict(artifact_schema='dace-g0-baseline-v1',source_revision=args.revision,
        methodology=dict(script_sha256=sha(Path(__file__).read_bytes()),python=sys.version,platform=platform.platform(),packages={name:importlib.metadata.version(name) for name in ('tiktoken','PyYAML','regex','requests')},encoding='o200k_base',encoding_ranks_sha256=sha(json.dumps(sorted((k.hex(),v) for k,v in encoding._mergeable_ranks.items()),separators=(',',':')).encode()),reading_text='UTF-8-sig decode, CRLF to LF only; no case/whitespace normalization for token counts; all metadata/fences included in full-text counts; each file separately tokenized then summed.',word_pattern=r"\b\w+(?:[-']\w+)*\b",baseline_boundary='Only tracked blobs at the pinned main commit. New DACE specification/reports/scripts and ignored/untracked work are excluded; raw original supplied specification identity is recorded separately.',limits=['Tokenizer counts estimate model context; not model-specific billing or reported usage.','Task sets are curated static reading estimates, not automated prerequisite closure or observed fresh-agent behavior.','No local project fixture or actual repeated reads included; observed cumulative use/outcomes remain null.','Analytical layer/role buckets are path heuristics, not ontology/classification changes.','Repeated prose is a candidate upper bound, not approved deletion or guaranteed token saving.']),
        tracked=aggregate(rows),markdown=aggregate(markdown),non_markdown=aggregate([r for r in rows if not r['is_markdown']]),
        markdown_class=grouping('doc_class'),conceptual_layer=grouping('layer'),content_role=grouping('content_role'),
        size_statistics=dict(mean_bytes=statistics.mean(r['bytes'] for r in markdown),median_bytes=statistics.median(r['bytes'] for r in markdown),mean_tokens=statistics.mean(r['tokens'] for r in markdown),median_tokens=statistics.median(r['tokens'] for r in markdown)),
        largest_markdown=sorted(markdown,key=lambda r:r['tokens'],reverse=True)[:15],
        examples_and_aids={name:dict(files=sum(r['path'].startswith(name) for r in rows),markdown=sum(r['path'].startswith(name) for r in markdown)) for name in ('examples/','templates/','profiles/','tools/','docs/Reviews/','docs/Planning/','docs/studies/')},
        duplicated_prose=dict(groups=len(duplicates),extra_tokens_upper_bound=sum(r['extra_tokens_upper_bound'] for r in duplicates),groups_detail=duplicates),
        repeated_sections=[dict(section=title,text=value,paths=paths,occurrences=len(paths)) for (title,value),paths in sections.items() if len(paths)>1],
        tasks=task_rows,source_ledger=dict(entries=len(ledger['entries']),dispositions=dict(Counter(r['disposition'] for r in ledger['entries'])),source_sets=[{k:r[k] for k in ('repository','entry_count')} for r in ledger['source_sets']]),files=rows)
    args.output.write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8',newline='\n')
    print(json.dumps({k:result[k] for k in ('tracked','markdown','markdown_class','content_role','size_statistics')},indent=2))


if __name__ == '__main__':
    main()
