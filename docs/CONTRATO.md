# Imperium · contrato de contenido y puente propuesto 0.1

Este módulo usa la base imperium.conversacion/1.0 y añade campos obligatorios del perfil imperium.puente/0.1. Los lectores estrictos anteriores necesitan adaptador. El contrato de Cinematic Studio M10 sigue pendiente de comparación. Ningún identificador implica la existencia de un personaje renderizado, un audio o un escenario gráfico.

## Archivos y unidades

| Campo | Contenido y regla |
|---|---|
| formato, contrato, version | Familia del JSON, perfil de integración y revisión editorial del guion. La versión no identifica el contrato M10. |
| mision_id, conversacion_id, inicio | Módulo IMP-PR, conversación estable PR-002 y nodo inicial completo. No reasignar identificadores al corregir texto. |
| titulo, contexto, escenario, escenario_id | Nombre visible, situación inicial, descripción de la escena y clave lógica como ESC-PR-002. |
| protagonista_id, personaje_id, perfil | PER-ALVARO responde. PER-JUAN interviene. Perfil contiene vinculo, actividad, registro, motivacion y limites. |
| variantes | Mapa de clave a descripción. En PR-002 hay abierto, cauto y social. Mantener la variante elegida durante la sesión. |
| evaluacion | minimo y maximo de turnos, escala ordenada y regla. Cada turno incluye intervención y elección. La réplica final no agrega turno. |
| nodos, desenlaces | Diccionarios indexados por id. Destinos compartidos, sin ciclos. Un nodo puede alcanzarse a distinta profundidad. |
| fuentes | Lista de id, documento, estado y alcance. Los identificadores de fuente son locales al diálogo. Una ficha del catálogo remite a una fuente del conjunto. |
| editorial | estado en_revision, corregir o aprobado y nota. Se aplica al guion y a cada nodo. La aprobación humana del guion se distingue de la aprobación de arquitectura. |

## Nodo y decisión

| Campo | Semántica |
|---|---|
| id, titulo, intervencion | Identificador de nodo, título de revisión y texto del interlocutor. |
| emocion, emocion_id, intensidad | Estado observado, clave local de actuación y entero de 1 a 3 (leve, visible, marcado). Intensidades propuestas. Sin equivalencia automática con M10. |
| gesto, gesto_id | Indicación corporal y clave local de dirección. No obliga a reproducir un clip. |
| intencion, intencion_id | Objetivo del interlocutor en el nodo y del socio en cada opción. Los códigos identifican ocurrencias concretas y no un vocabulario global de emociones o intenciones. |
| competencia, fuentes, editorial | Criterio de aprendizaje, referencias de la escena y estado de revisión. |
| opciones | Tres alternativas. id estable, texto, tecnica, intencion, intencion_id, puntos, feedback, conocimientos y transiciones. Los puntos 0, 1 y 2 valoran la decisión. La letra no es la nota. |
| conocimientos | Lista de referencias id y version. Vacía cuando no hay una afirmación de producto vinculada. Una opción débil también puede depender de un concepto. |
| transiciones | Cada elemento contiene id, si y destino. Buscar coincidencia exacta con la variante antes del comodín *. Los destinos finales incluyen replica_final en la transición. |
| desenlaces | id, resultado comercial, emocion, emocion_id, intensidad, gesto y gesto_id. La respuesta verbal se toma de la transición entrante. |

En PR-002-INI la opción C dirige a NECESIDAD para abierto, CAUTO para cauto y SOCIAL para social. La emoción y el gesto pertenecen al destino. Resolver siempre por si, nunca por orden. La puntuación pedagógica es la suma sobre dos por turno. No hay premio por cita, castigo por desinterés ni puntos automáticos por documentación. El visor muestra por separado la evidencia y la reacción. Los 30 segundos son el objetivo de la presentación inicial, sin medición automática de voz.

## Conocimiento y respaldo

knowledge/Centro-MetaEdu.json es la copia inicial. tipo identifica imperium.centro/1. mision es el diálogo activo, otras conserva los demás. catalogo guarda nombre, valor, version, fuente, estado y terminos. relaciones declara origen, tipo y destino. cola conserva propuestas, base, fuente (source), fragmento, motivo y cambios por opción. registro conserva decisiones. historial guarda fecha, etiqueta y snapshot completo sin historial recursivo. huellas es opcional. Las referencias de los diálogos requieren el catálogo de la misma revisión para recuperar su contexto íntegro.

Guardar respaldo genera imperium.respaldo/1 con data y sha256 sobre JSON.stringify(data) UTF-8. Detecta cambios accidentales, no autentica al autor. Restaurar / importar verifica el resumen y la lógica del conjunto antes de sustituirlo. Un JSON individual incorpora o reemplaza un diálogo de identificador coincidente con dependencias compatibles. Para reinstalar usá el respaldo completo. Las copias iniciales sin envoltorio siguen disponibles para desarrollo. El estado de las partidas efímeras no forma parte del respaldo.

El archivo conserva fuentes registradas, referencias y extractos incorporados. No descarga adjuntos históricos ni clona GitHub.

## Módulo 02 · Objeciones

IMP-OBJ comparte el contrato imperium.puente/0.1. OBJ-001 reutiliza PER-LAURA y PER-ALVARO y usa ESC-OBJ-001 para un segundo encuentro independiente. El perfil es una clave definida por cada conversación. OBJ-001 admite preocupada, analitica y frontal. La selección sorpresa se resuelve una vez por partida antes de la primera decisión.

Leer evaluacion.minimo y evaluacion.maximo del JSON. El rango de prospección sigue siendo 3–5 y el de objeciones es 4–8. La extensión no exige un nuevo esquema. Las etiquetas de emoción y gesto son indicaciones para el adaptador. La réplica terminal pertenece a la transición. No trasladar automáticamente el permiso de contacto entre encuentros.

OBJ-002 reutiliza PER-JUAN y PER-ALVARO en ESC-OBJ-002, taller de Juan. Se carga por separado de PR-002. Perfiles plazo, interes y numeros. La elección C de INI conduce respectivamente a PLAZO, VENTAJA o GRUPOS. El texto de las hojas de cálculo es ficticio. Evitar exponer las respuestas o los plazos del turno siguiente antes de votar.
