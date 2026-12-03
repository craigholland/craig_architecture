from pathlib import Path
import sys,tempfile,shutil,json,hashlib,re
OUT=Path(__file__).resolve().parent
GUIDE=Path('C:/Users/craig/AppData/Local/Temp/craig-wp13-approved-38b4d6f/spec')
sys.path.insert(0,str(GUIDE/'tools'))
from doclib import validate,read_document
scratch=OUT/'scratch';scratch.mkdir(exist_ok=True)
with tempfile.TemporaryDirectory(prefix='review-ontology-',dir=scratch) as temp:
    root=Path(temp)
    for name in ['review.md','supplement.md']:
        shutil.copyfile(OUT/name,root/name)
    for name in ['base_metadata.md','general_content.md']:
        shutil.copyfile(GUIDE/'docs/Authoritative/Canon/Ontology'/name,root/name)
    docs,errors=validate(root,check_catalog=False)
    result={'template_source':str(GUIDE/'docs/Authoritative/Canon/Ontology'),'temporary_validation_only':True,'copied_native_template_count':2,'deliverable_scratch_excluded':True,'errors':errors,'documents':{name:{'id':read_document(OUT/name).meta['id'],'doc_class':read_document(OUT/name).meta['doc_class'],'sha256':hashlib.sha256((OUT/name).read_bytes()).hexdigest(),'h2':re.findall(r'^## (.+)$',read_document(OUT/name).visible,re.M)} for name in ['review.md','supplement.md']}}
    (OUT/'report-ontology-check.json').write_text(json.dumps(result,indent=2),encoding='utf8')
    print(json.dumps(result,indent=2))
    assert not errors
