# Ejecución 2026-11-27 00:44 · rg35xx-plus-stock

## Entrada
- **Fichero:** rg35xx_sd.img
- **Origen:** Volcado de la microSD de fábrica con Win32 Disk Imager
- **Versión del firmware:** desconocido
- **Tamaño:** 15634268160 bytes
- **SHA-256:** dd2bee30d78630099771e72c012660b09dc7b6729f09417d84618da9ca0d35ae

## Entorno
- **Commit de la herramienta:** e94655e
- **Versión de la herramienta:** FirmScope 0.1.0
- **Herramientas externas:** binwalk 3.1.0
- **Sistema:** Ubuntu 24.04.1 LTS (WSL), Python 3.12.3

## Comando
```
firmscope analyze <entrada> --out <salida> 
```
(entrada: `/home/ivan/firmware/rg35xx_sd.img` · salida: `/home/ivan/firmscope-salidas/2026-11-27-0044-rg35xx-plus-stock`)

## Resultado
- **Estado:** correcto
- **Duración:** 456 s
- **Resumen de hallazgos:** critical: 0, high: 162, medium: 57, low: 9, info: 2, total: 230

## Observaciones
Misma entrada que la ejecución de 2026-11-26 21:35, con la corrección de los ficheros de traducción (e94655e) y la imagen copiada dentro de WSL: **456 s** (frente a 1.039 s leyendo desde `/mnt/d`).

- M3-CRED-002 baja de 252 a 7. Real: `wpa_passphrase` en `/etc/hostapd/hostapd.conf`. Falsos positivos que quedan: `secret` en `/etc/ssl/openssl.cnf` (valor de ejemplo) y 5 líneas `secretag`/`secretab` en catálogos de juegos de MAME (`catver.ini`, documentación de trucos).
- M3-KEY-001: 10 hallazgos. Falso positivo: `libgnutls.so`, que lleva claves de prueba internas de la biblioteca.
- Total: 475 → 230 hallazgos. Sin críticos.
- **Revisión manual de los 230:** 7 falsos positivos (6 de CRED-002 y 1 de KEY-001), es decir, 223 ciertos (96,96 %, redondeado a 97 % en la memoria). Detalle por regla en la tabla 2.4 de la memoria. En PERM-002 cada permiso está comprobado con debugfs, pero no se valoró uno a uno el impacto de los 200 hallazgos.
