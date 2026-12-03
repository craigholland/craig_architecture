"""Analyze hypothetical DACE layouts against pinned baseline files without moving them.

This explicit maintainer CLI writes only --output. It uses the existing parser
for supported Markdown references and reads a supplied issue-registration record.
No content, metadata, profile, history or repository-tool change is applied.
"""

from pathlib import Path
from collections import Counter
import argparse,hashlib,importlib.util,json,posixpath,sys
from urllib.parse import unquote,urlsplit

parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--root',type=Path,required=True)
parser.add_argument('--issues',type=Path,required=True)
parser.add_argument('--output',type=Path,required=True)
args=parser.parse_args()
ROOT=args.root.resolve()
BASE='210a98b3eb50a3675b4005881c3825835dcdc905'
baseline=json.loads((ROOT/'docs/Reviews/dace-assets/baseline.json').read_bytes())
created=json.loads(args.issues.read_bytes())
issues={r['code']:r for r in created['children']}
spec=importlib.util.spec_from_file_location('dace_design_doclib',ROOT/'tools/doclib.py')
library=importlib.util.module_from_spec(spec);sys.modules[spec.name]=library;spec.loader.exec_module(library)

def sha(raw):return hashlib.sha256(raw).hexdigest()
def frozen(path):return path.startswith(('docs/Reviews/','docs/studies/','docs/Planning/','docs/Authoritative/Canon/Ontology/','docs/Authoritative/Identity/','profiles/'))
def owner(path):
    if path=='README.md':return 'DACE-03'
    if path=='docs/README.md':return 'DACE-08'
    if path=='docs/Authoritative/Canon/Adoption/README.md':return 'DACE-05'
    if path.startswith(('docs/Reviews/','docs/studies/','docs/Planning/')):return 'DACE-09'
    if path=='templates/project-binding.md':return 'DACE-C03'
    if path.startswith('examples/python/'):return 'DACE-C01'
    if path in ('tools/doclib.py','tools/docs.py','tools/test_docs.py'):return 'DACE-C02'
    if path.startswith(('tools/','profiles/','docs/Authoritative/Identity/','docs/Authoritative/Canon/Ontology/')):
        return 'DACE-10' if path.startswith('tools/') else 'DACE-06'
    if path.endswith('__ai__.md') or path=='AGENTS.md' or path in ('.gitignore','.gitattributes','catalog.json'):return 'DACE-10'
    if path.startswith('docs/Authoritative/Canon/Adoption/'):return 'DACE-06'
    if path.startswith('docs/Authoritative/Canon/Architecture/LocalContracts/'):return 'DACE-05'
    if path.startswith(('docs/Authoritative/Canon/Architecture/','docs/Authoritative/Canon/DomainModeling/','docs/Authoritative/Canon/Persistence/','docs/Authoritative/Canon/IdentityAndAuthority/')):return 'DACE-04'
    if path.startswith('docs/Authoritative/Canon/'):return 'DACE-05'
    if path.startswith('templates/'):
        if any(word in path for word in ('deviation','upgrade')):return 'DACE-06'
        if any(word in path for word in ('component-contract','domain-model','state-boundary','schema-change')):return 'DACE-04'
        return 'DACE-05'
    if path.startswith('examples/'):
        if any(word in path for word in ('compact-adoption','delegated-revision')):return 'DACE-06'
        if any(word in path for word in ('agent','workflow','delegation','contract-reconciliation','local-contract','grounded-capability','operation','runtime','verification','evidence/','authority-change')):return 'DACE-05'
        return 'DACE-04'
    return 'DACE-10'

def hypothetical(path,limited=False):
    python='docs/Authoritative/Canon/Supplements/Python/'
    if limited:return path.replace(python,'docs/04-engineering/languages/python/',1) if path.startswith(python) else path
    mappings=[
      ('docs/Authoritative/Canon/Architecture/LocalContracts/','docs/04-engineering/agentic-development/local-contracts/'),
      ('docs/Authoritative/Canon/Architecture/','docs/02-architecture/foundations/'),
      ('docs/Authoritative/Canon/DomainModeling/','docs/02-architecture/domain-modeling/'),
      ('docs/Authoritative/Canon/Persistence/','docs/02-architecture/behavior-and-state/persistence/'),
      ('docs/Authoritative/Canon/IdentityAndAuthority/','docs/02-architecture/boundaries/identity-authority/'),
      ('docs/Authoritative/Canon/AgenticDevelopment/','docs/04-engineering/agentic-development/'),
      ('docs/Authoritative/Canon/Planning/','docs/04-engineering/delivery/planning/'),
      ('docs/Authoritative/Canon/Verification/','docs/04-engineering/verification/'),
      ('docs/Authoritative/Canon/CI/','docs/04-engineering/delivery/ci/'),
      ('docs/Authoritative/Canon/RepoManagement/','docs/04-engineering/delivery/repository-operations/'),
      (python,'docs/04-engineering/languages/python/'),
      ('docs/Authoritative/Canon/Supplements/','docs/04-engineering/technology/'),
      ('docs/Authoritative/Canon/Adoption/','docs/05-governance/adoption/'),
      ('docs/Authoritative/Canon/Ontology/','docs/05-governance/ontology/'),
      ('docs/Authoritative/Identity/','docs/05-governance/standards/'),
      ('docs/Reviews/','maintainer/reviews/'),('docs/Planning/','maintainer/buildout/'),('docs/studies/','maintainer/research/')]
    for before,after in mappings:
        if path.startswith(before):return after+path[len(before):]
    return path

rows=[];known={r['path'] for r in baseline['files']};graph=[]
for row in baseline['files']:
    path=row['path'];raw=(ROOT/path).read_bytes()
    assert sha(raw.replace(b'\r\n',b'\n'))==row['sha256'],path
    code=owner(path)
    rows.append(dict(source_path=path,source_blob=row['git_blob'],source_sha256=row['sha256'],document_id=row.get('id'),doc_class=row.get('doc_class'),conceptual_layer=row['layer'],target_path=path,action='preserve historical bytes/subject' if path.startswith(('docs/Reviews/','docs/Planning/','docs/studies/')) else 'preserve canonical decisions/template/profile; no meaning change authorized' if frozen(path) else 'retain path; only approved owner may propose scoped content/derived changes',implementation_owner_workstream=code,issue_number=issues[code]['number'],candidate_engineer='Codex' if code in ('DACE-06','DACE-09','DACE-10') else 'Dot; not dispatched' if code!='DACE-02' else 'Codex',approval_status='G2/G3 or separately authorized correction required; mapping is design only',physical_moves_selected=False))
    if row['is_markdown']:
        doc=library.read_document(ROOT/path)
        refs=[('markdown',r) for r in library.link_targets(doc.visible)]+[('metadata-related',r) for r in doc.meta.get('related',[])]
        for kind,ref in refs:
            parsed=urlsplit(ref)
            if parsed.scheme or parsed.netloc:continue
            resolved=(ROOT/path).parent.joinpath(unquote(parsed.path)).resolve() if parsed.path else (ROOT/path).resolve()
            if not resolved.is_relative_to(ROOT):continue
            target=resolved.relative_to(ROOT).as_posix()
            if target in known:graph.append(dict(source=path,target=target,reference=ref,kind=kind))

scenarios=[]
for ident,limited in [('A-logical-first',None),('B-python-only-move',True),('C-numbered-physical-layout',False)]:
    mapping={p:(p if limited is None else hypothetical(p,limited)) for p in known}
    assert len(set(mapping.values()))==len(known),'hypothetical target collision'
    moved={p for p in known if mapping[p]!=p}
    at_risk=[];broken=[]
    for edge in graph:
        if edge['source'] in moved or edge['target'] in moved:at_risk.append(edge)
        parsed=urlsplit(edge['reference'])
        actual=mapping[edge['source']] if not parsed.path else posixpath.normpath(posixpath.join(posixpath.dirname(mapping[edge['source']]),unquote(parsed.path)))
        if actual!=mapping[edge['target']]:broken.append(edge)
    # Mirror the actual selected() path boundary without exporting/moving files.
    def selected(name):
        return name in ('README.md','docs/README.md','tools/README.md','tools/requirements.txt','docs/Authoritative/Identity/core-profile-obligations.md','docs/Authoritative/Identity/initial-profile-and-version-policy.md','docs/Authoritative/Identity/initial-release-scope.md','docs/Authoritative/Identity/approval-and-deviation-policy.md') or name.startswith(('docs/Authoritative/Canon/','templates/','examples/','profiles/')) or (name.startswith('tools/') and name.count('/')==1 and name.endswith('.py'))
    excluded_after_move=[p for p in moved if selected(p) and not selected(mapping[p])]
    scenarios.append(dict(id=ident,hypothetical_only=True,recommended=ident=='A-logical-first',moved_files=len(moved),moved_markdown=sum(p.endswith('.md') for p in moved),incident_reference_occurrences=len(at_risk),literal_references_no_longer_resolve_to_intended_target=len(broken),affected_source_documents=len({e['source'] for e in broken}),consumer_files_lost_by_unchanged_export_selector=len(excluded_after_move),lost_consumer_paths=sorted(excluded_after_move),broken_reference_detail=broken,mapping=[dict(source=p,target=mapping[p]) for p in sorted(moved)]))

result=dict(artifact_schema='dace-information-architecture-proposal-v1',governing_document='dace-02-information-architecture.md',source_revision=BASE,status='G2 proposal, not implemented or approved',issue=issues['DACE-02']['url'],method=dict(script_sha256=sha(Path(__file__).read_bytes()),literal_reference_boundary='Supported Markdown links and metadata.related between baseline files; fragments retained but not separately re-slugged. Not all native JSON references, templates encoded as code, external HEAD links or runtime dependencies are counted.',frozen_input='All baseline working bytes normalize to the exact committed bytes. New G0/G1 preparation outputs excluded.',limits=['Reference counts are hypothetical literal-resolution observations, not actual moves or implemented fixes.','Option C is one concrete interpretation of the illustrative tree, not an approved target.','Native profile/catalog/source-ledger and hard-coded tool path effects require the separate qualitative inventory; link totals are a lower boundary for migration work.','No before/after consumer reading savings or agent outcomes are claimed.']),file_count=len(rows),markdown_count=sum(r['source_path'].endswith('.md') for r in rows),owner_counts=dict(Counter(r['implementation_owner_workstream'] for r in rows)),reference_occurrences=len(graph),scenarios=scenarios,files=rows)
args.output.write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8',newline='\n')
print(json.dumps({k:result[k] for k in ('file_count','markdown_count','owner_counts','reference_occurrences')},indent=2))
print(json.dumps([{k:v for k,v in row.items() if k not in ('lost_consumer_paths','broken_reference_detail','mapping')} for row in scenarios],indent=2))
