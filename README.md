# Imperium Dialogue Engine · SAI Professional Training

Fuente central de conversaciones, conocimiento y evaluación de Imperium. La edición MetaEdu entrena prospección en 30 segundos. El motor cinematográfico mantiene sus propios recursos y su dirección audiovisual.

## Módulo 02 · Manejo de objeciones · prioridad formativa

El [Manual Maestro SAI v1.0](docs/Manual_Maestro_SAI_v1.0.md) es el documento rector. Consultar [instrucciones y discrepancias](docs/EDICION-SAI.md). Los términos oficiales vigentes prevalecen en hechos y condiciones. El piloto de Laura v1.2 sigue en revisión. Usar su [rúbrica de ocho dimensiones](knowledge/OBJ-001.rubrica.json) con [evaluateSAI](integration/evaluate-sai.mjs) al final. Los puntos por puerta siguen disponibles para compatibilidad.

[OBJ-001 · ¿Esto es una pirámide?](conversations/drafts/OBJ-001.json) · [Guía del instructor](docs/OBJ-001.md). Selecciona el módulo 02 en el laboratorio o abre lab/Imperium-MetaEdu.html#OBJ-001. Uso en ensayo mediante python tools/consume.py OBJ-001 --preview. Elige una clave de variantes del archivo y respeta sus límites de decisiones.

[OBJ-002 · Siempre ganan los que entran primero](conversations/drafts/OBJ-002.json) · [Guía del taller](docs/OBJ-002.md). Ensayo con Juan mediante python tools/consume.py OBJ-002 --preview. El módulo 02 admite ambos escenarios, Laura y Juan.

## PR-001 · Precio y condiciones

[Guía de la revisión 1.1](docs/PR-001-precio.md). En el perfil de dudas, B → B lleva al turno sobre el precio. B → A → C permite practicar la explicación del cierre y el seguimiento autorizado. La actualización del 11 de diciembre permanece como instantánea histórica, con textos anteriores.

## Nuevo ensayo · PR-010

[Crear la oportunidad](conversations/drafts/PR-010.json) entrena cómo responder a una confidencia, explorar una objeción de fondo y reconocer una negativa. [Guía del instructor y rutas](docs/PR-010.md). En el laboratorio, elegir «Ya perdió dinero» para trabajar las invitaciones o «Perfil sorpresa» para descubrir la predisposición durante la conversación. Para el motor usar python tools/consume.py PR-010 --preview.

## Integración prioritaria de Juan

[PR-002 · El reencuentro](conversations/drafts/PR-002.json) está disponible para ensayo con el perfil imperium.puente/0.1. La aprobación de la dirección editorial 0.4 no equivale a aprobar las tres conversaciones completas. Los cambios de la conferencia del 11 de diciembre están en revisión separada.

| Contenido inicial | Nodos | Opciones | Rutas únicas | Ejecuciones por perfil combinadas |
|---|---:|---:|---:|---:|
| [PR-001 · Vi tu publicación](conversations/drafts/PR-001.json) | 28 | 84 | 141 | 261 |
| [PR-002 · El reencuentro](conversations/drafts/PR-002.json) | 27 | 81 | 159 | 315 |
| [PR-003 · Un nuevo contacto](conversations/drafts/PR-003.json) | 25 | 75 | 129 | 237 |
| [PR-010 · Crear la oportunidad](conversations/drafts/PR-010.json) | 21 | 63 | 129 | 237 |
| [OBJ-001 · ¿Esto es una pirámide?](conversations/drafts/OBJ-001.json) | 86 | 258 | 2004 | 2004 |
| [OBJ-002 · Siempre ganan los que entran primero](conversations/drafts/OBJ-002.json) | 20 | 60 | 351 | 647 |

## Procedimiento para Codex en Cinematic Studio

Usar [index.json](index.json) como punto de entrada estable. Contiene la ruta, versión, estado editorial y SHA-256 por conversación. Leer el índice y sus dependencias desde el mismo commit. Para una primera prueba, ejecutar desde la raíz del proyecto cinematográfico con Git y Python 3.10 o posterior. En Windows se puede usar py -3 en lugar de python.

    git clone https://github.com/alvarogarcia33/imperium-dialogue-engine.git ../imperium-content
    python ../imperium-content/tools/consume.py PR-002 --preview --out .generated/imperium/PR-002.json

Incorporar estas dos órdenes al paso de preparación de cada ensayo, una vez realizado el clon inicial.

    git -C ../imperium-content pull --ff-only
    python ../imperium-content/tools/consume.py PR-002 --preview --out .generated/imperium/PR-002.json

Detener la compilación si falla cualquier orden. La salida es un recurso generado e ignorable en Git. También puede leerse por salida estándar omitiendo --out. En producción retirar --preview, usar un commit revisado y registrar el SHA consumido con git -C ../imperium-content rev-parse HEAD. El lector bloquea borradores por defecto. La instalación del paso de preparación en Cinematic Studio corresponde al repositorio de destino.

### Comportamiento del adaptador

Usar [integration/dialogue.mjs](integration/dialogue.mjs) desde el clon o implementar el mismo contrato en el lenguaje del motor. Para un JSON ya verificado, el siguiente ejemplo produce la reacción de Juan ante la opción C.

    import {start, choose} from './integration/dialogue.mjs'
    const first = start(data, 'cauto', {preview:true})
    const next = choose(data, first, 'PR-002-INI-C')
    console.log(next.id, next.line)

1. Asociar ESC-PR-002 con la cafetería, PER-JUAN con el interlocutor y PER-ALVARO con el protagonista. Mantener el perfil durante todo el recorrido.
2. Presentar la intervención y sus tres opciones. Conservar los identificadores al cambiar el orden visual. Resolver primero la regla exacta del perfil, después el comodín. La primera transición del arreglo puede ser el comodín.
3. Para la apertura C se espera PR-002-NECESIDAD con abierto, PR-002-CAUTO con cauto y PR-002-SOCIAL con social. Mostrar la línea devuelta una sola vez. Conservar el estado anterior para retroceder.
4. Tomar emoción, intensidad y gesto del nodo o desenlace de destino. En un desenlace, la réplica verbal pertenece a la transición. No cuenta como otra decisión.
5. Al terminar, para Laura en OBJ-001 aplicar la rúbrica descrita arriba. En los demás ejercicios mostrar resultado comercial, puntos sobre el doble de decisiones y feedback por opción. Consultar el catálogo por id y versión para la evidencia. La reunión, la emoción y la certeza documental son dimensiones independientes.

El [contrato](docs/CONTRATO.md) describe el puente actual. La correspondencia final con Misión 10 se valida en Cinematic Studio.

## Estructura y uso

| Ruta | Responsabilidad |
|---|---|
| [conversations/drafts](conversations/drafts) y [approved](conversations/approved) | Un JSON canónico por conversación. Solo los guiones aprobados se habilitan para producción. |
| [knowledge](knowledge) | Catálogo, relaciones y respaldo completo de la edición base. |
| [sources](sources) | Registro de evidencia y referencias verificables al repositorio histórico privado [loi-strategic-knowledge](https://github.com/alvarogarcia33/loi-strategic-knowledge). |
| [updates](updates/2026-12-11) | Análisis, propuestas, vínculos y laboratorio para ensayar cambios pendientes. |
| [lab](lab/Imperium-MetaEdu.html) | Laboratorio y Knowledge Engine sin conexión. Descargar el HTML y abrirlo en un navegador. |
| [docs](docs) | [Guía completa del instructor](docs/Guia-MetaEdu.pdf), [inicio rápido](docs/Inicio-rapido.pdf), [método y aperturas](docs/Metodologia.txt). |
| [schemas](schemas) y [tools](tools) | Esquema JSON, lector, reconstrucción, detección de impacto y generación de guías. |
| [tests](tests) | Validaciones estructurales, recorridos, controles del navegador y pruebas del adaptador. |
| [history](history) | Versiones anteriores a la centralización. Después de la migración consultar git log. |

## Publicación editorial

Editar la conversación independiente y las fichas relacionadas. Conservar identificadores, registrar la fuente y revisar todas las referencias afectadas. Mantener propuestas en updates hasta decisión humana. Si se modifica una versión aprobada, conservar la vigente en main y preparar el cambio en una rama. Al aprobar, actualizar versión y estados de todos los nodos, mover el archivo a approved y actualizar enlaces. La fecha, el alcance y el motivo deben quedar en el registro de revisión y en el commit correspondiente.

    python tools/build.py
    python tests/validate.py
    node tests/integration.mjs
    node tests/obj-001.mjs
    python tests/browser.py
    python tests/browser.py --preview

Ver [dependencias](tests/README.md). Regenerar las guías afectadas con python tools/guia.py. Revisar los cambios y crear un commit descriptivo por actualización aprobada, por ejemplo «PR-002 v1.1 · confirma lugar y horario tras el cierre por alternativas». Tras publicar, leer de nuevo index.json y comprobar el hash del JSON desde GitHub.
