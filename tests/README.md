# Verificación de MetaEdu

Desde la raíz, con Python 3.10 o posterior, instalar jsonschema y playwright. Para Chromium administrado por Playwright ejecutar python -m playwright install chromium. También se puede definir CHROMIUM con la ruta al ejecutable de Chromium.

    python tests/validate.py
    python tests/browser.py
    python tests/browser.py --preview

Validación del 14/12/2026. Se ejecutaron las tres órdenes. En la edición de cuatro escenarios se comprobaron 558 secuencias únicas y 1050 ejecuciones por perfil. La instantánea de revisión de diciembre conserva 417 y 789 respectivamente. PR-010 añade 129 secuencias y 237 ejecuciones. Se verifican seis rutas pedagógicas, perfil sorpresa y alerta de insistencia. El escenario de Juan tiene 27 nodos, 81 opciones y 159 rutas únicas. Sus perfiles abierto, cauto y social generan 123, 105 y 87 ejecuciones respectivamente.

Las pruebas de navegador ejercitan el voto por teclado, comparación, cronómetro, retorno, evaluación, repetición, respaldo y tamaños de pantalla. En revisión, las aprobaciones se simulan en memoria. No se escriben cambios editoriales. Los informes Pruebas.json y Validacion.json son los originales de la edición MetaEdu. La verificación del contrato audiovisual debe realizarse en el motor de destino.

OBJ-001 v1.2 · Ejecutar además node tests/obj-001.mjs. El piloto tiene 86 nodos, 258 opciones, 2004 secuencias y 2004 ejecuciones entre ocho perfiles. Se verifica la evaluación con orden invertido, corrección explícita, rechazo, cobertura y controles QA01–QA20 por recorrido y anclajes textuales. Los anclajes detectan regresiones y no sustituyen revisión semántica humana. El test de Chromium vota por ID y comprueba el resultado en pantalla. La versión histórica 11/12 conserva su método.

OBJ-002 mantiene sus 351 secuencias y 647 ejecuciones. El conjunto de seis ejercicios suma 2913 secuencias y 3701 ejecuciones.
