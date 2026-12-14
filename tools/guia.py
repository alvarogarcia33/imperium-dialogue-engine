from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.utils import simpleSplit
import json,subprocess
from pathlib import Path
for alias,font in [('R','Liberation Sans'),('B','Liberation Sans:style=Bold'),('S','Liberation Serif')]:
 fm.registerFont(TTFont(alias,subprocess.check_output(['fc-match','-f','%{file}',font]).decode()))
navy='#102F41';gold='#FFCF81';teal='#086756';grey='#425b6a';light='#eaf3f2'
c=Canvas('docs/Guia-MetaEdu.pdf',pagesize=(595,842))
c.setTitle('MetaEdu | Prospección en 30 segundos · Guía de Álvaro')
ms=[json.loads(Path(json.loads(Path('index.json').read_bytes())['conversations']['PR-00%d'%i]['path']).read_bytes()) for i in range(1,4)]
def box(x,y,w,h,col):
 c.setFillColor(col);c.rect(x,842-y-h,w,h,stroke=0,fill=1)
def txt(x,y,s,size=12,font='R',color=navy,w=507,step=None):
 lines=simpleSplit(s,font,size,w);c.setFont(font,size);c.setFillColor(color)
 for line in lines:
  c.drawString(x,842-y,line);y+=step or size*1.24
 return y
def page(label,title,id,level=0):
 global y
 c.bookmarkPage(id);c.addOutlineEntry(title,id,level,closed=True)
 box(0,0,595,52,navy);txt(38,32,'IMPERIUM    /    METAEDU',11,'B',gold);txt(330,32,label,10,'B','#ffffff',250)
 box(38,800,520,1,'#b2c9c9');txt(38,818,'PROSPECCIÓN EN 30 SEGUNDOS     /     USO DEL INSTRUCTOR',9,'B',grey);txt(530,818,str(c.getPageNumber()).zfill(2),10,'B')
 y=txt(38,91,title,26,'S',navy,523)+7
def block(label,body,sz=12):
 global y
 y=txt(39,y,label,12,'B',teal)+4;y=txt(39,y,body,sz,'R',navy,514)+14
def finish():
 assert y<812,(c.getPageNumber(),y)
 c.showPage()
def dest(k,text,x,y):
 txt(x,y,text,10,'B',teal);c.linkRect('',k,(x,842-y-4,x+200,842-y+12),relative=0,thickness=0)
page('01    /    SALA DE ZOOM','Cómo dirigir la práctica','inicio')
block('Apertura sugerida · 1 minuto','«Hoy van a decidir por mí. Yo voy a conversar con tres personas y ustedes eligen qué respondo. Voten A, B o C en el chat cuando diga “ahora”. Antes de ver la reacción, quiero que alguien me explique qué escuchó para elegir esa frase».')
block('Preparación · antes de compartir','Descarga Imperium-MetaEdu.html y ábrelo en Chrome o Edge. Comparte solo la ventana del laboratorio y mantén esta guía en otra pantalla. Elige Pantalla completa. Acuerda que todos envíen su voto al mismo tiempo. El instructor cuenta los votos y selecciona la mayoría.')
block('Dinámica sugerida · 30 minutos','0–4 min · Explica las cinco etapas y pide una apertura en voz alta. 4–10 min · Laura y el interés que despierta una publicación. 10–19 min · Juan y el cierre progresivo. 19–26 min · Daniela y las objeciones. 26–30 min · Cada participante repite su apertura con una mejora.')
block('Control de la sala','A, B o C registra la elección. La flecha derecha avanza tras la reacción. La izquierda vuelve a votar. Comparar muestra reacciones sin notas. Al terminar, despliega las alternativas y repite una decisión. El reloj es opcional y no graba audio.')
block('Si hay empate','Pide a una persona de cada grupo una frase de justificación. Compara las consecuencias y vuelve a votar. Distingue una respuesta incompleta de una que vulnera un límite.')
block('Accesos directos · pulsa el nombre del escenario','La página 2 resume la metodología, la 3 incluye aperturas y la 4 ofrece rutas para practicar. Cada ficha posterior contiene las tres decisiones y sus destinos.')
for z in ms:dest(z['conversacion_id'],z['conversacion_id']+'   '+z['titulo'],39,y);y+=19
finish()
page('02    /    MÉTODO','Cinco etapas y una señal para avanzar','metodo')
for title,body in [
('01    Conecta','Usa el nombre y una referencia real. Si conoces a Juan, pregunta por su taller. Si acabas de conocer a Daniela, parte de lo que ella contó. Evita inventar afinidad.'),
('02    Posiciónate','Di qué haces con un verbo y un objeto concreto. «Formo equipos que comercializan productos digitales». Comprueba si otra persona podría repetir tu actividad sin aprender siglas.'),
('03    Despierta interés','Nombra una situación relevante para esa persona. Para Laura puede ser explicar un precio. Para Juan, explorar otra actividad. Una aspiración no es un resultado prometido. Haz una pausa.'),
('04    Descubre','Si pregunta por precio o compra, contesta primero. Si comparte una dificultad, devuélvela en tus palabras y pregunta por la prioridad. La curiosidad no equivale a aceptar una cita.'),
('05    Concreta','Con interés explícito, ofrece dos días reales. Después acota la franja y confirma hora, canal o lugar, propósito y duración. Si ya propuso una hora, úsala. Si pide tiempo, acuerda un seguimiento con permiso. Si rechaza, termina.'),
('Cómo interpretar la evaluación','2 · Respuesta adaptada al momento. 1 · Respuesta útil con una oportunidad de mejora. 0 · Estrategia mal situada para esa señal. Una cita no otorga puntos. Una negativa respetada puede cerrar un recorrido perfecto.'),
('Pregunta final','«¿Qué palabras de la otra persona justificaron avanzar y cuáles nos indicaban que convenía detenernos?»')]:block(title,body)
finish()
page('03    /    ENSAYO','Tres aperturas para decir en voz alta','ejemplos')
for z,i,label in zip(ms,[1,2,0],['Laura · Pregunta por el equipo','Juan · Recupera el vínculo','Daniela · Conecta con su sector']):
 a=z['nodos'][z['inicio']]['opciones'][i];block(label,'«'+a['texto']+'»',13);y=txt(39,y-4,a['feedback'],11,'R',grey)+18
block('Ensayo de 30 segundos','Activa el reloj cuando empiece a hablar el participante. Si termina en 18 segundos, deja el silencio. Pregunta al grupo qué actividad entendió y qué pregunta le haría. En la segunda vuelta, quita una frase y conserva el propósito.')
finish()
paths=[[('abierto','BAABC','Laura · práctica de precio'),('cauto','BA BB'.replace(' ',''),'Laura · compra anterior')],[('abierto','CAABC','Juan · cierre por alternativas'),('abierto','CB AAB'.replace(' ',''),'Juan · escuchar antes de agendar'),('abierto','CAC A'.replace(' ',''),'Juan · horario y agenda')],[('cauto','AABC','Daniela · costo antes de la cita'),('social','ABC','Daniela · prioridad distinta')]]
paths[1][2]=('abierto','CAB B'.replace(' ',''),'Juan · seguimiento autorizado')
page('04    /    RUTAS DE PRÁCTICA','Rutas para conducir la discusión','rutas')
for z,routes in zip(ms,paths):
 for v,letters,label in routes:
  k=z['inicio'];score=0
  for ch in letters:
   a=z['nodos'][k]['opciones']['ABC'.index(ch)];score+=a['puntos'];ts=a['transiciones'];k=next((t for t in ts if t['si']==v),ts[0])['destino']
  block(label+'    /    '+' · '.join(letters),z['variantes'][v]+'   /   '+str(score)+' de '+str(2*len(letters))+' puntos. '+z['desenlaces'][k]['resultado']+'.',11)
block('Control de información comercial','La referencia de Olympia del 4 de septiembre de 2026 sobre Sai World Tour y Gain Matrix describe adquisición de un NFT de ciudad, invitación a dos nuevos propietarios y condiciones de avance. No acredita un precio actual, un pago automático ni resultados futuros. Verifica la ficha vigente antes de una decisión real. La reunión gratuita es una oferta del personaje.',11)
finish()
for z in ms:
 p=z['conversacion_id'];ns=z['nodos'];fs=z['desenlaces']
 page(p+'    /    ÍNDICE',z['titulo'],p)
 block(z['perfil']['vinculo']+'   /   '+z['perfil']['actividad'],z['contexto'])
 block('Uso de las fichas','Pulsa un título para ir a la ficha. Cada destino enlaza con el turno siguiente. La etiqueta «resto» se aplica cuando no hay una condición específica para el perfil. Las reacciones finales cierran el recorrido.')
 for i,(k,n) in enumerate(ns.items()):
  dest(k,'%02d    '%(i+1)+n['titulo'],39+260*(i//14),y+(i%14)*28)
 finish()
 for k,n in ns.items():
  page(p+'    /    '+k.split('-')[-1],n['titulo'],k,1)
  y=txt(39,y,n['competencia']+'   /   '+n['emocion']+'   ·   '+n['gesto'],10,'B',teal)+5
  y=txt(39,y,'«'+n['intervencion']+'»',15,'S',navy,518)+9
  for i,a in enumerate(n['opciones']):
   box(38,y-13,518,21,light)
   y=txt(45,y,'ABC'[i]+'    /    '+a['tecnica']+'     ·     '+str(a['puntos'])+' de 2',10,'B',teal)+12
   y=txt(43,y,a['texto'],11,'R',navy,506)+4
   for t in a['transiciones']:
    d=t['destino'];tag=('Resto' if len(a['transiciones'])>1 else 'Reacción') if t['si']=='*' else z['variantes'][t['si']]
    r=t.get('replica_final') or ns[d]['intervencion'];nxt=ns[d]['titulo'] if d in ns else fs[d]['resultado']
    top=y;y=txt(43,y,tag+'  ·  «'+r+'»  →  '+nxt,9.5,'B',teal,505)+4
    if d in ns:c.linkRect('',d,(40,842-y+3,552,842-top+10),relative=0,thickness=0)
   y=txt(43,y,a['feedback'],10.3,'R',grey,505)+15
  dest(p,'Volver al índice del escenario',39,782);dest('inicio','Volver a la guía de sala',356,782)
  assert y<782,(k,y)
  finish()
c.save()
