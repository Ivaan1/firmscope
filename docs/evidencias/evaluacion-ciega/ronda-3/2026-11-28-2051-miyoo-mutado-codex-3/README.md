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
<!-- Revisar a mano: falsos positivos, fallos de la herramienta, diferencias con ejecuciones anteriores -->
