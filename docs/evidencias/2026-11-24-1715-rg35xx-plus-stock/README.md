# Ejecución 2026-11-24 17:15 · rg35xx-plus-stock

## Entrada
- **Fichero:** rg35xx_sd.img
- **Origen:** Volcado de la microSD de fábrica con Win32 Disk Imager
- **Versión del firmware:** desconocido
- **Tamaño:** 15634268160 bytes
- **SHA-256:** dd2bee30d78630099771e72c012660b09dc7b6729f09417d84618da9ca0d35ae

## Entorno
- **Commit de la herramienta:** f57f781
- **Versión de la herramienta:** FirmScope 0.1.0
- **Herramientas externas:** binwalk 3.1.0
- **Sistema:** Ubuntu 24.04.1 LTS (WSL), Python 3.12.3

## Comando
```
firmscope analyze <entrada> --out <salida> 
```
(entrada: `/home/ivan/firmware/rg35xx_sd.img` · salida: `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock`)

## Resultado
- **Estado:** correcto
- **Duración:** 265 s
- **Resumen de hallazgos:** critical: 0, high: 1164, medium: 96, low: 5, info: 1, total: 1266

## Observaciones
**Primera ejecución completa sobre la imagen real**, tras la corrección de M2. Respecto a la ejecución anterior (15:15, 0 hallazgos por falta de memoria en binwalk), M2 ahora lee la tabla GPT: 7 particiones. Se omiten Roms, boot-resource y env (vfat/desconocido) y boot (android-boot). Se extraen rootfs, appfs y UDISK (ext4). Solo p5 "rootfs" se reconoce como rootfs Linux. Metadatos con debugfs: 93.315 entradas.

**Revisión manual de los 1.266 hallazgos:**

| Regla | Hallazgos | Revisión |
|---|---|---|
| M3-CRED-002 | 1.123 | **Casi todos falsos positivos:** 1.098 son código Python de bibliotecas (`/usr/lib/python3*`, p. ej. `self.password = password`). Reales: `wpa_passphrase` en `/etc/hostapd/hostapd.conf` (8 caracteres). |
| M3-KEY-001 | 36 | **Reales:** claves de host SSH en `/etc/ssh/ssh_host_{rsa,ecdsa,ed25519}_key`, iguales en todas las unidades. **Falsos positivos:** binarios que solo contienen el texto de la cabecera (`ssh`, `sshd`, `libgnutls`, `magic.mgc`...) y claves de autotests de pycryptodome. |
| M3-PERM-002 | 101 (+179 sin mostrar) | **Reales:** `/root` y `/root/.bashrc` 0777, `/etc/ssl/private` 0777, `/etc/polkit-1/localauthority/*` 0777, y scripts de `/mnt/mod/ctrl/*.sh` y del actualizador `/mnt/mod/update/` 0777 de root. **Fallo de la regla:** el límite de 100 se aplicaba antes de ordenar por severidad. |
| M3-PERM-001 | 5 | Esperables (`ssh-keysign`, `snap-confine`, `fusermount3`...). |
| M3-SVC-001 | 1 | `/etc/init.d/ssh`. No se comprobó si está habilitado en systemd (`ssh.service` no se reconocía). |

No hay hallazgos de M3-CRED-001 (cuentas) ni de M3-OTA-001, aunque existe un actualizador (`/mnt/mod/update/update.sh` + `update.py`) que hay que revisar a mano.

**Correcciones a raíz de esta ejecución** (commit 9a7e468): CRED-002 ignora código de terceros y exige literales en código fuente; KEY-001 exige una clave completa (cabecera, cuerpo base64 y END); PERM-002 ordena antes de recortar y marca como alto todo script escribible por todos; SVC-001 reconoce `ssh.service` en systemd.

**Pendiente:** analizar también las particiones appfs y UDISK, que se extraen pero no son un rootfs completo.
