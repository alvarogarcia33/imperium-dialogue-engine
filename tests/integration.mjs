import {start,choose} from '../integration/dialogue.mjs'
import {readFileSync} from 'node:fs'
import assert from 'node:assert/strict'
const read=p=>JSON.parse(readFileSync(p,'utf8'))
const index=read('index.json')
for (const [id,item] of Object.entries(index.conversations)) {
 const d=read(item.path)
 if (item.status!=='aprobado') assert.throws(()=>start(d,'abierto'),/aprobación/)
 let count=0
 function walk(s){
  assert.ok(s.line)
  if(s.ended){
   assert.ok(s.steps.length>=d.evaluacion.minimo && s.steps.length<=d.evaluacion.maximo)
   assert.ok(d.desenlaces[s.id].resultado)
   count++
   return
  }
  for(const a of d.nodos[s.id].opciones){
   const next=choose(d,s,a.id)
   assert.equal(next.points,s.points+a.puntos)
   walk(next)
  }
 }
 for(const profile of Object.keys(d.variantes)){
  const s=start(d,profile,{preview:true})
  if(id==='PR-002' && ['1.0','1.1'].includes(d.version)){
   const next=choose(d,s,'PR-002-INI-C')
   assert.equal(next.id,'PR-002-'+({abierto:'NECESIDAD',cauto:'CAUTO',social:'SOCIAL'})[profile])
  }
  walk(s)
 }
 console.log(id,count)
}

for(const {path} of Object.values(index.conversations)){
 const d=read(path), p=d.conversacion_id+'-'
 if(!d.nodos[p+'COSTO']) continue
 for(const a of d.nodos[p+'COSTO'].opciones) assert.match(a.texto,/520 dólares/)
 assert.doesNotMatch(JSON.stringify(d.nodos),/no tengo (el precio|una cifra|una cotización)|precio tengo que verificarlo/i)
 if(p!=='PR-001-') continue
 let s=start(d,'cauto',{preview:true})
 for(const letter of 'BBBAC'){
  if(s.steps.length===2) assert.equal(s.id,p+'COSTO')
  if(s.steps.length===3) assert.equal(s.id,p+'CIERRE')
  s=choose(d,s,s.id+'-'+letter)
 }
 assert.equal(s.id,p+'FC')
 assert.equal(s.points,9)
}
