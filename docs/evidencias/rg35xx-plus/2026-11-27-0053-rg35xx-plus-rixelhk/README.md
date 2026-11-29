# Ejecución 2026-11-27 00:53 · rg35xx-plus-rixelhk

## Entrada
- **Fichero:** rg35xx_sd_post_rixelhk.img
- **Origen:** Volcado de la microSD tras instalar RixelHK (Win32 Disk Imager)
- **Versión del firmware:** desconocido
- **Tamaño:** 15634268160 bytes
- **SHA-256:** 5415b95faab09f88e392169bbff4e7609556266e80e0aebe48726b9e0d8ae2ea

## Entorno
- **Commit de la herramienta:** e94655e
- **Versión de la herramienta:** FirmScope 0.1.0
- **Herramientas externas:** binwalk 3.1.0
- **Sistema:** Ubuntu 24.04.1 LTS (WSL), Python 3.12.3

## Comando
```
firmscope analyze <entrada> --out <salida> 
```
(entrada: `/home/ivan/firmware/rg35xx_sd_post_rixelhk.img` · salida: `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk`)

## Resultado
- **Estado:** correcto
- **Duración:** 533 s
- **Resumen de hallazgos:** critical: 0, high: 163, medium: 57, low: 9, info: 2, total: 231

## Observaciones
Volcado de la misma microSD tras instalar RixelHK y usar la consola. Comparado con la stock (2026-11-27 00:44), los hallazgos son idénticos salvo **uno nuevo**: M3-CRED-002, clave WiFi (`psk`) en claro en `/etc/NetworkManager/system-connections/***.nmconnection`.

- **Esa clave no la introduce RixelHK:** es la red WiFi a la que se conectó la consola antes del volcado. El riesgo es que la microSD no está cifrada: quien la obtenga se lleva la clave de la red del usuario.
- **Hay más ficheros que en la stock:** +39 en rootfs, +2 en appfs y +4 en UDISK. FirmScope no indica cuáles; solo que no dan hallazgos nuevos. RixelHK se instala en la partición de juegos (FAT), que FirmScope no analiza.
- **Privacidad:** el nombre de la red WiFi del usuario se ha sustituido por `***` en `report.json`, `report.md` y `report.html` antes de versionar la evidencia.
