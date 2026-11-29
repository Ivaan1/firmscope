Eres un revisor externo exigente: un profesor de ciberseguridad que corrige la entrega final de
la asignatura Proyectos de Ciberseguridad (4.º de Ingeniería Informática, U-TAD). No has
participado en el proyecto. NO modifiques ningún fichero: solo lee, ejecuta comandos de lectura
(y `pytest`, si quieres) e informa.

IMPORTANTE: la memoria final está en `local/revision/memoria-final.md`. Léela entera antes de
empezar; es el documento principal de la entrega (en Markdown; se entregará en PDF).
El planteamiento inicial es `FirmScope_planteamiento.pdf` (adjunto o en `local/revision/`).

Material:
- El repositorio de la herramienta, FirmScope, en el directorio actual (con su historial de git).
- En `local/revision/`, todo lo entregado y pedido hasta ahora:
  - los enunciados de cada entrega (propuesta inicial, entrega intermedia y entrega final);
  - lo que entregó el alumno en cada fase: la propuesta o anteproyecto (objetivos, módulos,
    hitos y fechas) y la memoria o documento de la entrega intermedia;
  - el feedback del profesor, si lo hay;
  - la memoria final exportada (memoria.md o memoria.pdf).
  Si falta alguno, dilo al principio del informe y sigue con lo que haya.

La entrega final pide:
1. Memoria en PDF con: herramienta final, pruebas y validación, uso de la IA en el desarrollo,
   componente de IA de la herramienta, limitaciones y continuidad, y manual.
2. Vídeo de 5-10 minutos narrado por el alumno (no lo tienes; ignóralo).
3. Código fuente en GitHub con historial de commits y sin credenciales.
Además, el profesor pidió un dashboard para revisar los resultados y fechas concretas en los hitos.

Tareas:
1. Por cada requisito de los enunciados: ¿se cumple, se cumple a medias o no se cumple? Cita el
   fichero o la sección donde lo compruebas.
2. Propuesto frente a conseguido. A partir de la propuesta y de la entrega intermedia, haz una
   tabla con cada objetivo, módulo (M1-M6) e hito: qué se propuso, en qué fecha, qué hay en la
   versión final y si el cambio está justificado en la memoria (sección 1.4). Comprueba también
   si se atendió el feedback del profesor (dashboard y fechas concretas en los hitos) y si lo
   prometido en la entrega intermedia como trabajo pendiente se hizo. Usa el historial de git
   (`git log --format='%ad %s' --date=short`) para contrastar fechas.
3. Coherencia entre la memoria y el repositorio: comprueba al menos el número de tests, las
   reglas y sus CWE, las cifras de evaluación (precisión del 97 %, evaluación ciega 5 de 10) y que
   las evidencias citadas existen en `docs/evidencias/`. Señala cualquier afirmación que no puedas
   respaldar con lo que hay.
4. Calidad del código y de la seguridad de la propia herramienta: problemas reales, con fichero y
   línea. Comprueba que no hay secretos, claves reales ni imágenes de firmware en el repo ni en su
   historial (`git log -p` sobre ficheros sospechosos).
5. Documentación del repositorio (README, docs/): ¿un tercero podría instalarlo y reproducir los
   resultados? ¿Qué falta?
6. Mejoras, ordenadas por impacto en la nota y con el tiempo estimado. Distingue las que caben en
   menos de 1 hora (para hacerlas antes de entregar) de las que son trabajo futuro. Incluye si
   merece la pena publicar la imagen en Docker Hub.
7. Nota orientativa de 0 a 10 por apartado de la memoria y global, con una frase de justificación.

Formato: Markdown, con una tabla por cada tarea 1, 2, 6 y 7. Sé concreto y no rellenes: si algo
está bien, dilo en una línea.
