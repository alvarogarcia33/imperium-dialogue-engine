import assert from 'node:assert/strict'
import {readFileSync} from 'node:fs'
import {createHash} from 'node:crypto'
import {start,choose} from '../integration/dialogue.mjs'
import {evaluateSAI} from '../integration/evaluate-sai.mjs'
const raw=readFileSync('conversations/drafts/OBJ-001.json'),d=JSON.parse(raw),r=JSON.parse(readFileSync('knowledge/OBJ-001.rubrica.json'))
assert.equal(createHash('sha256').update(raw).digest('hex'),r.sha256)
const prefix='OBJ-001-',nodes=d.nodos, seen=new Set, routes=new Set, ends=new Set
let runs=0,corrected=0,blocked=0
const reversed=structuredClone(d)
for(const n of Object.values(reversed.nodos)) n.opciones.reverse()
assert.equal(Object.values(r.pesos).reduce((a,b)=>a+b),100)
assert.deepEqual(Object.keys(r.inicio),Object.keys(d.variantes))
assert.equal(Object.keys(r.opciones).length,3*Object.keys(nodes).length)
function walk(s,b){
 assert.deepEqual(s,b)
 if(s.ended){
  const result=evaluateSAI(d,r,s)
  if(s.steps.length&&result.records.at(-1).puntos===0)assert.ok(result.retry&&!['Dominio','Competente'].includes(result.label))
  assert.deepEqual(result,evaluateSAI(reversed,r,b))
  const ids=s.steps.map(o=>o.optionId.slice(prefix.length))
  assert.ok(s.steps.length>=4&&s.steps.length<=8)
  assert.ok(result.coverage>0&&result.coverage<=100&&result.score>=0&&result.score<=100)
  assert.ok(result.records.every(rec=>rec.estados.every(x=>x>=0&&x<=100)))
  if(s.points===s.steps.length*2)assert.equal(result.score,100)
  if(Object.keys(result.critical).length){assert.ok(result.score<=49);blocked++}
  if(result.records.some(x=>x.reparadas.length))corrected++
  if(ids.includes('AMIGAS-A'))assert.ok(['CORDIAL','RUPTURA'].includes(s.id.slice(12)))
  if(s.id.endsWith('-CITA'))assert.ok(ids.includes('CITA-C')&&ids.includes('DOCUMENTO-A'))
  if(s.id.endsWith('-ENVIO'))assert.ok(ids.includes('FILTRO-C')||ids.includes('SOLO-B'))
  if(ids.includes('CITA-B')||ids.includes('FILTRO-B'))assert.ok(s.id.endsWith('-LIMITE'))
  if(ids.includes('ARRIBA-C'))assert.match(ids[2],/^IGUAL-/)
  if(ids.includes('EMPRESA-A'))assert.ok(ids.some(x=>x.startsWith('BOLSA-')))
  if(ids.includes('INI-C'))assert.ok(ids[1].includes('-TRASC-')||ids[1].startsWith('DEFENSA-'))
  runs++;ends.add(s.id);routes.add(ids.join('/'));return
 }
 const n=nodes[s.id], lines=new Set
 seen.add(s.id)
 const lengths=n.opciones.map(a=>a.texto.split(/\s+/).length)
 assert.ok(Math.max(...lengths)<=1.5*Math.min(...lengths),n.id)
 for(const a of n.opciones){
  const rule=r.opciones[a.id]
  assert.ok(rule.niveles.length===8&&rule.niveles.every(x=>[0,0.5,1,null].includes(x)))
  assert.equal(rule.delta.length,4)
  assert.equal(n.opciones.find(x=>x.id===rule.practicar).puntos,2)
  const next=choose(d,s,a.id);lines.add(next.line)
  walk(next,choose(reversed,b,a.id))
 }
 assert.equal(lines.size,3,n.id)
}
for(const pr of Object.keys(d.variantes))walk(start(d,pr,{preview:true}),start(reversed,pr,{preview:true}))
assert.equal(seen.size,Object.keys(nodes).length);assert.equal(ends.size,Object.keys(d.desenlaces).length)
function best(k){return nodes[prefix+k].opciones.find(x=>x.puntos===2)}
function check(k,re){assert.match(best(k).texto,re,k)}
function run(profile,path){
 let s=start(d,profile,{preview:true})
 for(const id of path)s=choose(d,s,s.id+'-'+id)
 return evaluateSAI(d,r,s)
}
// QA01–09. Editorial regression anchors in addition to full replay.
check('INI',/dudar/);check('CANJE',/14 días.*2.880 ESCUDO.*80 GAMEGOS.*Sin elección.*no se revierte/)
check('ACTIVOS',/deja de contar/);check('REINICIO',/No necesariamente/)
check('FALTA',/cero puntos/);check('DINERO',/80 puntos/);check('VENTA',/No hay plazo fijo/)
check('CALCULO',/3.200.*10.*2.880.*520.*2.680.*2.412/);check('BANCO',/retiro/)
assert.equal((3200-520)*0.9,2412);assert.equal(3200*0.9,2880)
// QA10–15
check('CARRERA',/6.1.3.*no recibo unidades ni remuneración/);check('PARIDAD',/cuenta la unidad.*no recibo remuneración/)
check('DIFERENCIAL',/No tengo esa cifra.*6.1.1/);check('REGISTRO',/Retiro/)
check('ORIGEN',/No tengo el desglose/)
const fixed=run('frontal','ACAB'),missed=run('frontal','ACAC')
assert.ok(fixed.score>missed.score&&fixed.score<100&&fixed.records.at(-1).reparadas.length===1&&missed.score<=49)
// QA16–20. Reordering checked for every step above.
assert.equal(run('vinculos','AAAB').score,100)
assert.equal(run('preocupada','ABCABC').score,100)
check('PORTAL',/probaría/);check('GRUPOS',/No conozco esa proporción/)
assert.ok(blocked&&corrected)
assert.throws(()=>evaluateSAI(d,r,start(d,'frontal',{preview:true})))
assert.throws(()=>evaluateSAI(d,{...r,version:'wrong'},{}))
console.log({runs,unique:routes.size,nodes:seen.size,ends:ends.size,blocked,corrected})
for(const [pr,route,end] of [
 ['producto','AAABAC','PAUSA'],['preocupada','AAAAC','CITA'],['equipo','ACABC','REVISION'],['carrera','ABCB','REVISION'],['continuidad','ABBBA','REVISION'],['analitica','AABB','PAUSA'],['frontal','ACBA','REVISION']
]){
 const report=run(pr,route)
 assert.equal(report.outcome,d.desenlaces[prefix+'FIN-'+end].resultado)
}
for(const a of nodes[prefix+'INI'].opciones){
 const lines=new Set()
 for(const pr of Object.keys(d.variantes)){
  const next=choose(d,start(d,pr,{preview:true}),a.id)
  lines.add(next.line)
  assert.notEqual(next.id,prefix+'INI')
 }
 assert.equal(lines.size,8)
}
for(const path of ['ABCABA','ABCABB']){
 const report=run('preocupada',path)
 assert.ok(report.retry && report.label.startsWith('Reensayar'))
 assert.equal(report.practice.id,report.records.at(-1).id)
}
assert.equal(run('preocupada','ABCABC').retry,null)
for(const pr of Object.keys(d.variantes)){
 const reactions=nodes[prefix+'INI'].opciones.map(o=>choose(d,start(d,pr,{preview:true}),o.id).line)
 assert.equal(new Set(reactions).size,3)
}
assert.ok(!nodes[prefix+'ACCESO'].opciones.some(o=>o.transiciones.some(t=>t.destino===prefix+'REQUISITOS')))
