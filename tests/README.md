# Verificación de MetaEdu

Desde la raíz, con Python 3.10 o posterior, instalar jsonschema y playwright. Para Chromium administrado por Playwright ejecutar python -m playwright install chromium. También se puede definir CHROMIUM con la ruta al ejecutable de Chromium.

    python tests/validate.py
    python tests/browser.py
    python tests/browser.py --preview

Validación del 14/12/2026. Se ejecutaron las tres órdenes. En la edición de cuatro escenarios se comprobaron 558 secuencias únicas y 1050 ejecuciones por perfil. La instantánea de revisión de diciembre conserva 417 y 789 respectivamente. PR-010 añade 129 secuencias y 237 ejecuciones. Se verifican seis rutas pedagógicas, perfil sorpresa y alerta de insistencia. El escenario de Juan tiene 27 nodos, 81 opciones y 159 rutas únicas. Sus perfiles abierto, cauto y social generan 123, 105 y 87 ejecuciones respectivamente.

Las pruebas de navegador ejercitan el voto por teclado, comparación, cronómetro, retorno, evaluación, repetición, respaldo y tamaños de pantalla. En revisión, las aprobaciones se simulan en memoria. No se escriben cambios editoriales. Los informes Pruebas.json y Validacion.json son los originales de la edición MetaEdu. La verificación del contrato audiovisual debe realizarse en el motor de destino.

Módulo 02 · OBJ-001 incorpora 615 secuencias únicas y 1107 ejecuciones por perfil. Las pruebas del navegador incluyen el cambio de módulo, sus cinco etapas, los tres perfiles y un rechazo. Los cinco escenarios combinados suman 2157 ejecuciones y 1173 secuencias de opciones.

OBJ-002 añade 351 secuencias y 647 ejecuciones, distribuidas en 215 para plazo, 203 para interes y 229 para numeros. La edición de seis escenarios suma 1524 secuencias y 2804 ejecuciones. Las cinco rutas de la guía de Juan se prueban con teclado en Chromium.
