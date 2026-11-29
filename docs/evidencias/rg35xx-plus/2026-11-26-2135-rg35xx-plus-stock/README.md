# Ejecución 2026-11-26 21:35 · rg35xx-plus-stock

## Entrada
- **Fichero:** rg35xx_sd.img
- **Origen:** Volcado de la microSD de fábrica con Win32 Disk Imager
- **Versión del firmware:** desconocido
- **Tamaño:** 15634268160 bytes
- **SHA-256:** dd2bee30d78630099771e72c012660b09dc7b6729f09417d84618da9ca0d35ae

## Entorno
- **Commit de la herramienta:** 7446b67
- **Versión de la herramienta:** FirmScope 0.1.0
- **Herramientas externas:** binwalk 3.1.0
- **Sistema:** Ubuntu 24.04.1 LTS (WSL), Python 3.12.3

## Comando
```
firmscope analyze <entrada> --out <salida> 
```
(entrada: `/mnt/d/fw/rg35xx_sd.img` · salida: `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock`)

## Resultado
- **Estado:** correcto
- **Duración:** 1039 s
- **Resumen de hallazgos:** critical: 0, high: 407, medium: 57, low: 9, info: 2, total: 475

## Observaciones
Primera ejecución con las particiones auxiliares: appfs se analiza montada en `/mnt/vendor` (detectado desde `/etc/init.d/launcher.sh`, 35.003 entradas). UDISK, sin punto de montaje conocido (7 entradas). La regla OTA detecta el actualizador del fabricante (4 hallazgos). Imagen leída desde `/mnt/d` (disco de Windows): 1.039 s.

**Falso positivo masivo:** 250 de los 252 hallazgos de M3-CRED-002 son ficheros de traducción del emulador PPSSPP (`/mnt/vendor/deep/ppsspp/assets/lang/*.ini`, p. ej. `Password = Contraseña`). Corregido en e94655e: CRED-002 ignora ficheros de traducción.
