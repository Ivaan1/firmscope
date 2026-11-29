# Ejecución 2026-11-28 19:50 · miyoo-mutado-codex

## Entrada
- **Fichero:** miyoo-mutado-codex.img
- **Origen:** Miyoo Mini Plus 0628 con 10 fallos y 3 señuelos sembrados por Codex (evaluación ciega)
- **Versión del firmware:** desconocido
- **Tamaño:** 16109350 bytes
- **SHA-256:** 4301f02f727685832dc2bdd8455e3317f96371f0a267b82d9e5fdda210632f78

## Entorno
- **Commit de la herramienta:** e94655e (con cambios sin commitear en firmscope/)
- **Versión de la herramienta:** FirmScope 0.1.0
- **Herramientas externas:** binwalk 3.1.0
- **Sistema:** Ubuntu 24.04.1 LTS (WSL), Python 3.12.3

## Comando
```
firmscope analyze <entrada> --out <salida> 
```
(entrada: `/home/ivan/firmware/miyoo-mutado-codex.img` · salida: `/home/ivan/firmscope-salidas/2026-11-28-1950-miyoo-mutado-codex`)

## Resultado
- **Estado:** correcto
- **Duración:** 4 s
- **Resumen de hallazgos:** critical: 1, high: 3, medium: 1, low: 0, info: 0, total: 5

## Observaciones
<!-- Revisar a mano: falsos positivos, fallos de la herramienta, diferencias con ejecuciones anteriores -->
