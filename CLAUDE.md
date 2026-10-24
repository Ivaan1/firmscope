# FirmScope

Proyecto de la asignatura Proyectos de Ciberseguridad (U-TAD 2026/27).

## Qué es
Herramienta en Python para analizar la seguridad del firmware de consolas portátiles
clon (Anbernic RG35XX, Miyoo Mini Plus). Recibe una imagen de firmware, la desempaqueta
con binwalk v3, ejecuta comprobaciones estáticas y genera un informe con cada hallazgo
trazado (regla, módulo, severidad, ruta, evidencia).

## Módulos
- M1 ingesta (`firmscope/ingest.py`)
- M2 extracción (`firmscope/extract.py`): binwalk v3 por CLI + localización de rootfs;
  metadatos del rootfs en `firmscope/metadata.py`
- M3 análisis estático (`firmscope/analyzers/`): analizadores registrados con `@register`
- M4 análisis OTA (pendiente)
- M5 triaje con IA, opcional (pendiente; config en `.env`, ver `.env.example`)
- M6 informe (`firmscope/report.py`): JSON + Markdown; HTML y dashboard en la entrega final

## Entregas
- Intermedia: extracción y análisis estático funcionando sobre un firmware real, con los
  primeros hallazgos y el detalle del uso de la IA.
- Final: además M4, M5, informe HTML y dashboard de resultados.

## Reglas del proyecto
- El firmware es entrada NO confiable: no ejecutar nada del firmware, no seguir enlaces
  simbólicos fuera del rootfs, leer solo ficheros regulares. Los analizadores acceden al
  rootfs únicamente a través de `RootfsContext` (`firmscope/analyzers/__init__.py`):
  `ctx.entries()` para permisos/propietarios/enlaces y `ctx.read()` para leer ficheros.
- No fiarse de los permisos del disco: para rootfs sacados de ext4, tsk_recover los pierde
  y los metadatos buenos vienen de debugfs (`firmscope/metadata.py`). Si
  `ctx.meta.owners_known` es False, uid/gid son None.
- Las rutas en los hallazgos son relativas a la raíz del rootfs (`/etc/shadow`).
- Nunca meter claves, credenciales ni imágenes de firmware en el repo.
- Código y documentación en español.
- Tests con pytest sobre rootfs sintéticos en `tmp_path`; binwalk se simula en los tests.

## Comandos
- Instalar: `python -m venv .venv` + `pip install -e ".[dev]"`
- Tests: `pytest`
- Uso: `firmscope analyze <imagen|rootfs> --out <dir>`
