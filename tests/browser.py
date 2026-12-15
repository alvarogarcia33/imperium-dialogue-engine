from playwright.sync_api import sync_playwright
from pathlib import Path
import json,os,sys
preview="--preview" in sys.argv
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('CHROMIUM'),args=['--no-sandbox','--disable-gpu'])
 t=b.new_page(viewport=dict(width=1280,height=720));errors=[]
 t.on('pageerror', lambda e:errors.append(str(e)))
 t.goto(Path('updates/2026-12-11/Imperium-Revision-1112.html' if preview else 'lab/Imperium-MetaEdu.html').resolve().as_uri())
 if preview:t.get_by_text("Ensayar propuestas en MetaEdu",exact=True).click()
 assert t.locator('#stage .tile').count()==(3 if preview else 4)
 if not preview:
  t.locator('#stage .module').click()
  assert t.locator('#stage .tile').count()==2
  t.locator('#stage button',has_text='Método SAI').click()
  assert 'Escucha' in t.locator('#stage').inner_text()
  t.locator('#ret').click()
  for profile,route,result,score in [('preocupada','ABCABC','REVISION',100),('analitica','AABB','PAUSA',100),('frontal','ACBA','REVISION',100),('vinculos','AAAB','CORDIAL',100),('continuidad','ABBBA','REVISION',100),('vinculos','AACA','RUPTURA',49)]:
   t.select_option('#v4',profile)
   t.locator('#stage .go').first.click()
   for letter in route:
    shown=t.evaluate("l=>nodeNow().opciones.findIndex(x=>x.id.endsWith('-'+l))",letter)
    assert shown>=0
    t.keyboard.press('ABC'[shown])
    t.keyboard.press('ArrowRight')
   assert t.evaluate("phase==='end' && trail.at(-1).t.destino")==('OBJ-001-FIN-'+result)
   assert ('SAI · '+str(score)+' / 100') in t.locator('#stage').inner_text(),t.locator('#stage').inner_text()[:320]
   t.evaluate('lobby()')
  for profile,route,result,score in [('plazo','CBCC','PRIORIDAD',8),('interes','CBAA','ENVIO',8),('numeros','CACBBABC','CITA',16),('numeros','CACAB','RESPETO',8),('plazo','ABAB','ESCRITO',4)]:
   t.select_option('#v5',profile)
   t.locator('#stage .go').nth(1).click()
   for letter in route:
    t.keyboard.press(letter)
    t.keyboard.press('ArrowRight')
   assert t.evaluate("phase==='end' && trail.at(-1).t.destino")==('OBJ-002-FIN-'+result),route
   assert t.evaluate("trail.reduce((n,x)=>n+x.a.puntos,0)")==score,route
   t.evaluate('lobby()')
  t.locator('#stage .module').click()
  t.select_option('#v3','sorpresa')
  t.locator('#stage .go').nth(3).click()
  assert t.evaluate("Object.hasOwn(scene.variantes,mode)")
  t.evaluate("vote(1);advance();undo();again()")
  assert t.evaluate("selected[3]==='sorpresa' && !room.innerText.includes(scene.variantes[mode])")
  t.evaluate("lobby()")
  assert t.input_value('#v3')=='sorpresa'
  for profile,route,result,points in [('abierto','BCBAC','CITA',10),('cauto','BABA','FICHA',8),('social','BBC','ESCUCHA',6),('cauto','BAAC','CAMBIO',6),('cauto','BAAA','DISTANCIA',4),('abierto','CBA','ESCUCHA',4)]:
   t.evaluate("([p,r])=>{begin(3,p);for(let c of r){vote('ABC'.indexOf(c));advance()}}",[profile,route])
   assert t.evaluate("phase==='end' && trail.at(-1).t.destino")==('PR-010-FIN-'+result)
   assert t.evaluate("trail.reduce((s,x)=>s+x.a.puntos,0)")==points
   if route=='BAAA':assert 'Revisen si ampliaron' in t.locator('#stage').inner_text()
  t.evaluate('lobby()')
 t.locator('#stage .go').nth(1).click();t.locator('#stage .choice').nth(2).click()
 t.locator('#stage button',has_text='Comparar alternativas').click()
 assert t.locator('#stage .row').count()==3
 t.locator('#stage button',has_text='Volver a votar').click()
 t.keyboard.press('c');t.keyboard.press('ArrowRight');t.keyboard.press('ArrowLeft')
 assert t.evaluate('trail.length')==0
 t.evaluate('again()');t.locator('#stage button',has_text='Iniciar 30 s').click()
 t.wait_for_timeout(1100);assert t.locator('#clock').inner_text()=='00:29'
 for c in 'caabc':
  t.keyboard.press(c);t.keyboard.press('ArrowRight')
 assert t.evaluate("phase==='end'&&trail.length===5")

 t.locator('#stage button',has_text='Repetir desde aquí').nth(1).click();assert t.evaluate('trail.length')==1
 t.evaluate('lobby()');t.locator('#stage button',has_text='Laboratorio editorial').click()
 assert t.evaluate("!document.body.classList.contains('room')")
 t.evaluate("home();previewChanges()" if preview else "home();lobby()")
 r=t.evaluate('''()=>{let result=[];for(let i=0;i<scripts().length;i++){let uniq=new Set(),depths={},profiles={}
 for(let v of Object.keys(scripts()[i].variantes)){begin(i,v);profiles[v]=0;
 function run(){if(!nodeNow()){if(trail.length<scene.evaluacion.minimo||trail.length>scene.evaluacion.maximo)throw Error('turn');profiles[v]++;let key=trail.map(x=>x.a.id).join('/');if(!uniq.has(key))depths[trail.length]=(depths[trail.length]||0)+1;uniq.add(key);if(!room.querySelector('.score'))throw Error('score');return}
 if(phase!=='ask'||room.querySelectorAll('.choice').length!==3||room.querySelector('.score'))throw Error('choices')
 for(let j=0;j<3;j++){vote(j);if(phase!=='reaction'||!room.textContent.includes(reaction(trail.at(-1).t))||room.querySelector('.score'))throw Error('reaction');advance();run();undo()}}
 run()}
 result.push({id:scene.conversacion_id,profiles,depths,unique:uniq.size})}return result}''')
 for w,h in [(1280,720),(1366,768),(1920,1080),(1024,660)]:
  t.set_viewport_size(dict(width=w,height=h))
  view=t.evaluate('''()=>{let worst=0,overflow=[];for(let i=0;i<scripts().length;i++){begin(i,Object.keys(scripts()[i].variantes)[0]);for(let k in scene.nodos){trail=k===scene.inicio?[]:[{t:{destino:k}}];ask();let s=room.querySelectorAll('.choice')[2].getBoundingClientRect().bottom;worst=Math.max(s,worst);if(s>innerHeight||room.scrollWidth>innerWidth)overflow.push(k)}}return [worst,overflow]}''')
  assert not view[1],(w,view)
 assert not errors,errors
 print(r)
 t.evaluate("leaveRoom();validate(db)")
 if preview:
  assert t.evaluate("""()=>{for(let q of [...db.cola]){inspect(q.id);q.reason='simulación';for(let e of Object.values(q.edits))e.decision='Aceptar propuesta';commit(q.id,true)}validate(db);return db.registro.length}""")==3
 assert t.evaluate("async()=>JSON.stringify(await unwrap(await wrap(db)))===JSON.stringify(db)")
 assert not errors
