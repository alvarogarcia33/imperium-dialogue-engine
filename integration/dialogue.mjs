// Pure reducer for a validated imperium.puente/0.1 conversation.
export function start(data, profile, {preview=false}={}) {
  if (data.formato!=='imperium.conversacion/1.0' || data.contrato!=='imperium.puente/0.1') throw Error('Contrato incompatible')
  if (!preview && (data.editorial.estado!=='aprobado' || Object.values(data.nodos).some(n=>n.editorial.estado!=='aprobado'))) throw Error('Pendiente de aprobación')
  if (!Object.hasOwn(data.variantes,profile)) throw Error('Perfil desconocido')
  return {profile, id:data.inicio, steps:[], ended:false, points:0, line:data.nodos[data.inicio].intervencion}
}

export function choose(data,state,optionId) {
  if (state.ended || state.steps.length>=data.evaluacion.maximo) throw Error('Recorrido cerrado')
  const option=data.nodos[state.id].opciones.find(o=>o.id===optionId)
  if (!option) throw Error('Opción ajena al nodo')
  const t=option.transiciones.find(x=>x.si===state.profile) ?? option.transiciones.find(x=>x.si==='*')
  const id=t.destino, ended=Object.hasOwn(data.desenlaces,id)
  const line=ended?t.replica_final:data.nodos[id].intervencion
  const steps=[...state.steps,{node:state.id,optionId,transition:t.id}]
  return {profile:state.profile,id,ended,line,steps,points:state.points+option.puntos}
}
