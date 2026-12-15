from pathlib import Path
import hashlib,json,os,sys,subprocess
import jsonschema
os.chdir(Path(__file__).resolve().parents[1])
if not __debug__:sys.exit('Ejecutar sin -O')
def read(p):return json.loads(Path(p).read_bytes())
def embedded(p):return json.loads(Path(p).read_text(encoding='utf8').split('id="datos">')[1].split('</script>')[0])
idx=read('index.json')['conversations']
assert set(x['path'] for x in idx.values())==set(p.as_posix() for p in Path('conversations').glob('*/*.json'))
base=read('knowledge/Centro-MetaEdu.json')
assert base==embedded('lab/Imperium-MetaEdu.html')
assert base['catalogo']==read('knowledge/catalogo.json') and base['relaciones']==read('knowledge/relaciones.json')
schema=read('schemas/conversacion.schema.json')
sources={f['id'] for f in read('sources/index.json')}
def test(b,baseline):
 ids=set()
 def unique(i):
  assert i not in ids,i
  ids.add(i)
 for rel in b['relaciones']:assert {rel['origen'],rel['destino']}<=set(b['catalogo'])
 for m in [b['mision'],*b['otras']]:
  cid=m['conversacion_id']
  assert (m["evaluacion"]["minimo"],m["evaluacion"]["maximo"])==((4,8) if cid.startswith("OBJ-") else (3,5))
  unique(cid)
  if baseline:
   path=idx[cid]['path']
   assert read(path)==m
   data=subprocess.check_output([sys.executable,'tools/consume.py',cid,'--preview'])
   assert data==Path(path).read_bytes()
   prod=subprocess.run([sys.executable,'tools/consume.py',cid],capture_output=True)
   assert (prod.returncode==0)==(m['editorial']['estado']=='aprobado')
   jsonschema.validate(m,schema)
  fs={f['id'] for f in m['fuentes']}
  assert fs<=sources
  ns,ends=m['nodos'],m['desenlaces']
  seen=set()
  routes=set()
  counts={}
  for key,n in {**ns,**ends}.items():
   unique(key)
   assert key==n['id']
   if key in ends:continue
   assert set(n['fuentes'])<=fs
   assert sorted(a['puntos'] for a in n['opciones'])==[0,1,2]
   for a in n['opciones']:
    unique(a['id'])
    assert a['feedback'].strip() and a['texto'].strip()
    for k in a['conocimientos']:
     fact=b['catalogo'][k['id']]
     assert fact['version']==k['version'] and fact['fuente'] in fs
    rules=[t['si'] for t in a['transiciones']]
    assert '*' in rules and len(set(rules))==len(rules) and set(rules)<=(set(m['variantes'])|{'*'})
    for t in a['transiciones']:
     unique(t['id'])
     assert t['destino'] in ns or (t['destino'] in ends and t['replica_final'].strip())
  def walk(key,profile,path):
   seen.add(key)
   if key in ends:
    assert m["evaluacion"]["minimo"]<=len(path)<=m["evaluacion"]["maximo"]
    routes.add(path)
    return 1
   assert len(path)<m["evaluacion"]["maximo"]
   total=0
   for a in ns[key]['opciones']:
    targets={t['si']:t['destino'] for t in a['transiciones']}
    total+=walk(targets.get(profile,targets['*']),profile,path+(a['id'],))
   return total
  for v in m['variantes']:counts[v]=walk(m['inicio'],v,())
  assert seen==set(ns)|set(ends)
  print(cid,len(ns),len(routes),sum(counts.values()),counts)
test(base,True)
folder=Path('updates/2026-12-11')
rev=read(folder/'Centro-1112.json')
assert rev==embedded(folder/'Imperium-Revision-1112.html')
opts={a['id']:a for m in [rev['mision'],*rev['otras']] for n in m['nodos'].values() for a in n['opciones']}
for q in rev['cola']:
 assert set(q['edits'])=={i for i,a in opts.items() if q['k'] in [r['id'] for r in a['conocimientos']]}
 for i,e in q['edits'].items():
  assert (opts[i]['texto'],opts[i]['feedback'])==(e['anterior'],e['previo'])
  opts[i].update(texto=e['texto'],feedback=e['feedback'])
test(rev,False)
