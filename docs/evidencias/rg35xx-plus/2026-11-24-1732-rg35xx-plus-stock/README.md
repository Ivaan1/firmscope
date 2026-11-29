# Ejecución 2026-11-24 17:32 · rg35xx-plus-stock

## Entrada
- **Fichero:** rg35xx_sd.img
- **Origen:** Volcado de la microSD de fábrica con Win32 Disk Imager
- **Versión del firmware:** desconocido
- **Tamaño:** 15634268160 bytes
- **SHA-256:** dd2bee30d78630099771e72c012660b09dc7b6729f09417d84618da9ca0d35ae

## Entorno
- **Commit de la herramienta:** 9a7e468
- **Versión de la herramienta:** FirmScope 0.1.0
- **Herramientas externas:** binwalk 3.1.0
- **Sistema:** Ubuntu 24.04.1 LTS (WSL), Python 3.12.3

## Comando
```
firmscope analyze <entrada> --out <salida> 
```
(entrada: `/home/ivan/firmware/rg35xx_sd.img` · salida: `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock`)

## Resultado
- **Estado:** correcto
- **Duración:** 242 s
- **Resumen de hallazgos:** critical: 0, high: 55, medium: 55, low: 9, info: 1, total: 120

## Observaciones
Misma entrada que las ejecuciones de las 15:15 y las 17:15, con las correcciones de falsos positivos (commit 9a7e468).

| Regla | 17:15 | 17:32 | Cambio |
|---|---|---|---|
| M3-CRED-002 | 1.123 | 2 | Desaparece el código de bibliotecas. Quedan `wpa_passphrase` en `/etc/hostapd/hostapd.conf` (real) y `secret` en `/etc/ssl/openssl.cnf` (valor de ejemplo del fichero por defecto de la distribución: falso positivo) |
| M3-KEY-001 | 36 | 10 | Quedan las 3 claves de host SSH de `/etc/ssh/` (reales). Las 6 claves de autotests y ejemplos bajan a severidad baja. `libgnutls.so` sigue marcada: contiene claves de prueba completas en el binario, falso positivo a efectos del dispositivo |
| M3-PERM-002 | 101 (+179) | 101 (+179) | Ahora se ordena antes de recortar: los 49 de severidad alta salen todos (`/root`, polkit, `/etc/ssl/private`, scripts de `/mnt/mod/`) |
| M3-SVC-001 | 1 | 2 | **Nuevo:** `ssh.service` está habilitado en systemd (`multi-user.target.wants`). Junto con las claves de host compartidas, el SSH arranca por defecto con la misma identidad en todas las unidades |
| M3-PERM-001 | 5 | 5 | Sin cambios |
| **Total** | **1.266** | **120** | −90 % de hallazgos |

**Falsos positivos que quedan:** `openssl.cnf` y `libgnutls.so` (2 de 120).

**Pendiente:** analizar las particiones appfs y UDISK, y revisar a mano el actualizador `/mnt/mod/update/` (M3-OTA-001 no lo marca).
