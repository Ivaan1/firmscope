# Ejecución 2026-11-28 19:57 · miyoo-mutado-codex-2

## Entrada
- **Fichero:** miyoo-mutado-codex.img
- **Origen:** Miyoo Mini Plus 0628 con fallos y señuelos sembrados por Codex (evaluación ciega, segundo intento)
- **Versión del firmware:** desconocido
- **Tamaño:** 16109350 bytes
- **SHA-256:** 966fb81efae04adcb1440861294ca80400c2ae5df6cd95ad21ff15b266dad0ab

## Entorno
- **Commit de la herramienta:** e94655e (con cambios sin commitear en firmscope/)
- **Versión de la herramienta:** FirmScope 0.1.0
- **Herramientas externas:** binwalk 3.1.0
- **Sistema:** Ubuntu 24.04.1 LTS (WSL), Python 3.12.3

## Comando
```
firmscope analyze <entrada> --out <salida> 
```
(entrada: `/home/ivan/firmware/miyoo-mutado-codex.img` · salida: `/home/ivan/firmscope-salidas/2026-11-28-1957-miyoo-mutado-codex-2`)

## Resultado
- **Estado:** correcto
- **Duración:** 4 s
- **Resumen de hallazgos:** critical: 1, high: 5, medium: 1, low: 0, info: 0, total: 7

## Observaciones
<!-- Revisar a mano: falsos positivos, fallos de la herramienta, diferencias con ejecuciones anteriores -->
