# Ejecución 2026-11-28 20:51 · miyoo-mutado-codex-3

## Entrada
- **Fichero:** miyoo-mutado-codex-3.img
- **Origen:** Miyoo con fallos realistas sembrados por Codex (tercera ronda, ciega), con M5
- **Versión del firmware:** desconocido
- **Tamaño:** 16109350 bytes
- **SHA-256:** 6fe2afb46726d9a02de4ea7a736186ee45f01d1cd1e24b67d13d98b8cfd49018

## Entorno
- **Commit de la herramienta:** e94655e (con cambios sin commitear en firmscope/)
- **Versión de la herramienta:** FirmScope 0.1.0
- **Herramientas externas:** binwalk 3.1.0
- **Sistema:** Ubuntu 24.04.1 LTS (WSL), Python 3.12.3

## Comando
```
firmscope analyze <entrada> --out <salida> --ai
```
(entrada: `/home/ivan/firmware/miyoo-mutado-codex-3.img` · salida: `/home/ivan/firmscope-salidas/2026-11-28-2051-miyoo-mutado-codex-3`)

## Resultado
- **Estado:** correcto
- **Duración:** 129 s
- **Resumen de hallazgos:** critical: 1, high: 4, medium: 2, low: 0, info: 0, total: 7

## Observaciones
**Código exacto de esta ejecución.** La ficha registra `e94655e` con cambios sin commitear porque se ejecutó antes de hacer commit. Esos cambios son los del commit `ed59262` (29/11): después de esta ejecución (20:51) no se modificó ningún fichero de `firmscope/`, solo documentación. Para repetirla, usar `ed59262`.

**M5:** gemini-3.8-flash, temperatura 0,2, salida JSON. Se enviaron 7 hallazgos y 60 de 95 ficheros candidatos (80.263 caracteres); 3 sugerencias y 0 respuestas descartadas. Con otro modelo, o con el mismo en otro momento, las sugerencias pueden variar.

**Resultado** (detalle en `../../README.md`): 5 de 10 vulnerabilidades detectadas (3 por las reglas y 2 por la IA) y 0 de 3 señuelos con hallazgo. Las dos críticas salen como altas. La tercera sugerencia de la IA (`/etc/core.sh`) es del firmware original y se comprobó a mano.
