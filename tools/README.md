# Herramientas

- consume.py lee el índice y verifica estado, contrato e integridad. Usa la biblioteca estándar de Python.
- build.py reconstruye índice, respaldo de MetaEdu y bloque JSON del laboratorio sin conexión. El HTML contiene el código del Knowledge Engine y la interfaz. Cambia los datos en conversations y knowledge antes de reconstruir. El laboratorio incluye los escenarios PR y OBJ disponibles.
- detectar.py compara fuentes de una carpeta local autorizada con un Centro JSON. Utiliza coincidencias por términos y huellas para proponer revisiones. Ejecutarlo desde un directorio de trabajo privado, con rutas absolutas. Instalar pypdf para PDF. Revisar los extractos antes de publicarlos. El enlace de respuestas a conceptos es explícito. El análisis semántico automático sigue pendiente.
- guia.py regenera los PDF de las tres conversaciones originales. PR-010 tiene su propia guía en docs/PR-010.md. Funciona con reportlab, fontconfig y Liberation Sans y Serif. Ejecutar desde la raíz y revisar las rutas de ejemplo al cambiar diálogos.

El laboratorio funciona sin credenciales. Guardar una copia del Centro conserva la cola y el historial local. Abrir una copia desde la interfaz editorial permite restaurar la sesión. Ninguna acción local del HTML escribe directamente en GitHub.
