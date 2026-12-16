// Pure optional companion to dialogue.mjs. Replay IDs, never displayed letters.
export function evaluateSAI(data, rubric, state) {
 if(data.conversacion_id!==rubric.id || data.version!==rubric.version || !Object.hasOwn(rubric.inicio,state.profile)) throw Error('Versión o perfil incompatible')
 const axes=Object.keys(rubric.pesos), values=axes.map(()=>[]), records=[], pending=new Map()
 let node=data.inicio, vector=[...rubric.inicio[state.profile]], best=null, focus=null
 for(const step of state.steps){
  const n=data.nodos[node], a=n?.opciones.find(x=>x.id===step.optionId)
  if(!a || step.node!==node) throw Error('Historial incompatible')
  const t=a.transiciones.find(x=>x.si===state.profile)??a.transiciones.find(x=>x.si==='*')
  if(t.id!==step.transition)throw Error('Transición incompatible')
  const row=rubric.opciones[a.id]
  row.niveles.forEach((v,i)=>{if(v!==null)values[i].push(v)})
  vector=vector.map((v,i)=>Math.min(100,Math.max(0,v+row.delta[i])))
  if(row.critica)pending.set(a.id,row.critica)
  const repaired=row.repara.map(s=>data.conversacion_id+'-'+s).filter(id=>pending.delete(id))
  const alt=n.opciones.find(x=>x.id===row.practicar)
  const record={id:a.id,turno:n.id,tema:n.competencia,tecnica:row.tecnica,frase:a.texto,explicacion:a.feedback,
   evidencia:a.conocimientos.map(x=>x.id),alternativa:alt.texto,rectificacion:row.rectifica,reparadas:repaired,
   estados:[...vector],puntos:a.puntos,reaccion:t.replica_final??data.nodos[t.destino].intervencion}
  records.push(record)
  if(!focus||record.puntos<focus.puntos)focus=record
  if(!best||record.puntos>best.puntos)best=record
  node=t.destino
 }
 if(!data.desenlaces[node] || !state.ended || state.id!==node)throw Error('Evaluar solo al finalizar')
 const dimensions={},round=x=>Math.round(x*10)/10
 let weight=0,total=0
 axes.forEach((key,i)=>{
  const v=values[i], w=rubric.pesos[key]
  if(!v.length){dimensions[key]=null;return}
  const earned=w*v.reduce((a,b)=>a+b,0)/v.length
  dimensions[key]={puntos:round(earned),peso:w,observaciones:v.length}
  total+=earned;weight+=w
 })
 const base=weight?round(100*total/weight):null
 const score=base===null?null:pending.size?Math.min(49,base):base
 const last=records.at(-1)
 const retry=rubric.opciones[last.id].reensayo??null
 const label=score===null?'Sin cobertura':score>=90?'Dominio':score>=75?'Competente':score>=60?'En desarrollo':'Repetir'
 if(retry)focus=last
 if(pending.size)focus=records.find(x=>pending.has(x.id))
 return {score,base,label:pending.size?'Repetir':retry?'Reensayar · '+retry:label,retry,coverage:weight,dimensions,critical:Object.fromEntries(pending),records,states:Object.fromEntries(rubric.ejes.map((k,i)=>[k,vector[i]])),
  strength:best.puntos===2?best:null,practice:focus,outcome:data.desenlaces[node].resultado,open:retry?last.explicacion:'La clasificación del programa y el origen económico de los pagos quedan sin acreditar. El cierre no autoriza contacto adicional.'}
}
