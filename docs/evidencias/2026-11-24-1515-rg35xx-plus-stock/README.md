# Ejecución 2026-11-24 15:15 · rg35xx-plus-stock

## Entrada
- **Fichero:** rg35xx_sd.img
- **Origen:** Volcado de la microSD de fábrica con Win32 Disk Imager
- **Versión del firmware:** desconocido
- **Tamaño:** 15634268160 bytes
- **SHA-256:** dd2bee30d78630099771e72c012660b09dc7b6729f09417d84618da9ca0d35ae

## Entorno
- **Commit de la herramienta:** 0416f06
- **Versión de la herramienta:** FirmScope 0.1.0
- **Herramientas externas:** binwalk 3.1.0
- **Sistema:** Ubuntu 24.04.1 LTS (WSL), Python 3.12.3

## Comando
```
firmscope analyze <entrada> --out <salida> 
```
(entrada: `/home/ivan/firmware/rg35xx_sd.img` · salida: `/home/ivan/firmscope-salidas/2026-11-24-1515-rg35xx-plus-stock`)

## Resultado
- **Estado:** con errores (no se localizó ningún rootfs Linux)
- **Duración:** 50 s
- **Resumen de hallazgos:** critical: 0, high: 0, medium: 0, low: 0, info: 0, total: 0

## Observaciones
**Ejecución fallida por un fallo de la herramienta, no por el firmware.** No se analizó nada: los 0 hallazgos no significan que el firmware sea seguro.

- binwalk v3 carga la entrada entera en memoria. Con el volcado completo de la microSD (15,6 GB) y 7,7 GB de RAM en WSL, se quedó sin memoria (`Failed to read file ... into memory: out of memory`, en `stderr_tail` de `report.json`).
- Aun así binwalk terminó con código 0. FirmScope 0.1.0 (commit 0416f06) solo miraba el código de salida, así que no lo detectó y generó un informe vacío con el aviso "no se localizó ningún rootfs Linux".
- La imagen es un disco GPT con 7 particiones, todas marcadas como "Microsoft basic data" (`sfdisk -l`), así que el tipo de partición no sirve para saber cuál es el sistema.

**Corrección:** M2 lee ahora la tabla de particiones, identifica cada sistema de ficheros por su firma y extrae solo las particiones Linux con debugfs/unsquashfs leyendo con desplazamiento, sin binwalk. Además, un error de memoria de binwalk ya se trata como un error. Ver la ejecución siguiente sobre la misma entrada.
