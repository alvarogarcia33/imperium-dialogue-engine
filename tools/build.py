"""Build runtime index and offline copies from the independent conversations."""
from pathlib import Path
import hashlib,json,os
os.chdir(Path(__file__).resolve().parents[1])
def read(p): return json.loads(Path(p).read_bytes())
def save(p,x): Path(p).write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
index={'schema':'schemas/conversacion.schema.json','knowledge':'knowledge/catalogo.json','conversations':{}}
items=index['conversations']
scripts=[]
for p in sorted(Path('conversations').glob('*/*.json'),key=lambda p:p.name):
 m=read(p)
 cid=m['conversacion_id']
 assert cid==p.stem and cid not in items
 state=m['editorial']['estado']
 assert (state=='aprobado')==(p.parent.name=='approved')
 if state=='aprobado':assert all(n['editorial']['estado']=='aprobado' for n in m['nodos'].values())
 items[cid]=dict(path=p.as_posix(),status=state,version=m['version'],sha256=hashlib.sha256(p.read_bytes()).hexdigest())
 if cid.startswith(('PR-','OBJ-')):scripts.append(m)
scripts.sort(key=lambda m:(m['mision_id']!='IMP-PR',m['conversacion_id']))
save('index.json',index)
c='knowledge/Centro-MetaEdu.json'
db=read(c)
db.update(mision=scripts[0],otras=scripts[1:],catalogo=read(index['knowledge']),relaciones=read('knowledge/relaciones.json'))
save(c,db)
lab=Path('lab/Imperium-MetaEdu.html')
first,rest=lab.read_text(encoding='utf8').split('id="datos">')
lab.write_text(first+'id="datos">'+json.dumps(db,ensure_ascii=False,separators=(',',':')).replace('<',r'\u003c')+'</script>'+rest.split('</script>',1)[1],encoding='utf8')

# Offline companion for the pilot. The original dialogue contract is unchanged.
rubric=read('knowledge/OBJ-001.rubrica.json')
assert rubric['sha256']==items['OBJ-001']['sha256'], 'Revisar y volver a vincular la rúbrica tras una edición'
src=Path('integration/evaluate-sai.mjs').read_text(encoding='utf8').replace('export function evaluateSAI','function evaluateSAI')
page=lab.read_text(encoding='utf8')
before,after=page.split('/*SAI_START*/')
lab.write_text(before+'/*SAI_START*/\nconst saiRubric='+json.dumps(rubric,ensure_ascii=False,separators=(',',':')).replace('<',r'\u003c')+';\n'+src+'/*SAI_END*/'+after.split('/*SAI_END*/')[1],encoding='utf8')
