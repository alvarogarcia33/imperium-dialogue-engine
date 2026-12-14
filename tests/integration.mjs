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
   assert.ok(s.steps.length>=3 && s.steps.length<=5)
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
  if(id==='PR-002' && d.version==='1.0'){
   const next=choose(d,s,'PR-002-INI-C')
   assert.equal(next.id,'PR-002-'+({abierto:'NECESIDAD',cauto:'CAUTO',social:'SOCIAL'})[profile])
  }
  walk(s)
 }
 console.log(id,count)
}
