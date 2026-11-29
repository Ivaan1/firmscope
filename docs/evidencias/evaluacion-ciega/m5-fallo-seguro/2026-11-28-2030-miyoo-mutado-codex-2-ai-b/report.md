# Informe FirmScope

Generado: 2026-11-28T19:30:29+00:00 · FirmScope 0.1.0

## Entrada

| Campo | Valor |
|---|---|
| path | `/home/ivan/firmware/miyoo-mutado-codex.img` |
| kind | `image` |
| file_type | `desconocido` |
| size | `16109350` |
| md5 | `3a4325bbdc26d3c4fc4187f6179abed9` |
| sha256 | `966fb81efae04adcb1440861294ca80400c2ae5df6cd95ad21ff15b266dad0ab` |

## Extracción

- binwalk 3.1.0, código de salida 0
- Comando: `/home/ivan/.cargo/bin/binwalk -M -e -q -C /home/ivan/firmscope-salidas/2026-11-28-2030-miyoo-mutado-codex-2-ai-b/extracted -l /home/ivan/firmscope-salidas/2026-11-28-2030-miyoo-mutado-codex-2-ai-b/binwalk.json /home/ivan/firmware/miyoo-mutado-codex.img`

## Rootfs analizados

- `/home/ivan/firmscope-salidas/2026-11-28-2030-miyoo-mutado-codex-2-ai-b/extracted/miyoo-mutado-codex.img.extracted/23B000/squashfs-root`
  - Metadatos leídos con unsquashfs de `/home/ivan/firmscope-salidas/2026-11-28-2030-miyoo-mutado-codex-2-ai-b/extracted/miyoo-mutado-codex.img (offset 0x23b000)`
  - 520 entradas, 366 enlaces simbólicos

## Resumen

| Severidad | Hallazgos |
|---|---|
| critical | 1 |
| high | 6 |
| medium | 1 |
| low | 0 |
| info | 0 |
| **total** | **8** |

## Hallazgos

| # | Severidad | Regla | Módulo | Ruta | Título |
|---|---|---|---|---|---|
| 1 | critical | M3-SVC-001 | M3 | `/etc/init.d/rcS` | Telnet sin autenticación en el arranque: telnetd -l sh |
| 2 | high | M3-CRED-001 | M3 | `/etc/passwd` | Hash de contraseña en /etc/passwd (legible por todos): root |
| 3 | high | M3-CRED-002 | M3 | `/etc/fleet/enrollment.json` | Secreto en claro (access_token) |
| 4 | high | M3-CRED-002 | M3 | `/etc/provisioning.conf.example` | Secreto en claro (service_password) |
| 5 | high | M3-KEY-001 | M3 | `/etc/ota/release-signing.pem` | Clave privada embebida (PRIVATE KEY) |
| 6 | high | M3-PERM-002 | M3 | `/etc/display/panel-calibration.ini` | Fichero escribible por todos |
| 7 | high | M3-SVC-001 | M3 | `/etc/profile` | Servicio remoto en el arranque: telnetd |
| 8 | medium | M3-SVC-002 | M3 | `/etc/inittab` | Shell sin contraseña en la consola (consola por defecto) |

### 1. [CRITICAL] Telnet sin autenticación en el arranque: telnetd -l sh

- **Regla:** M3-SVC-001 · **Módulo:** M3 · **CWE:** CWE-1188, CWE-319
- **Ruta:** `/etc/init.d/rcS`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-28-2030-miyoo-mutado-codex-2-ai-b/extracted/miyoo-mutado-codex.img.extracted/23B000/squashfs-root`

telnetd lanza directamente una shell (normalmente de root) sin pedir usuario ni contraseña: cualquiera en la misma red obtiene root (CWE-306).

**Evidencia:**

```text
línea 12: telnetd -l sh
```

**Recomendación:** Desactivar el servicio por defecto o dejar que el usuario lo active, con credenciales propias de cada dispositivo.

### 2. [HIGH] Hash de contraseña en /etc/passwd (legible por todos): root

- **Regla:** M3-CRED-001 · **Módulo:** M3 · **CWE:** CWE-258, CWE-916
- **Ruta:** `/etc/passwd`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-28-2030-miyoo-mutado-codex-2-ai-b/extracted/miyoo-mutado-codex.img.extracted/23B000/squashfs-root`

/etc/passwd es legible por cualquier usuario, así que el hash se puede atacar por fuerza bruta sin conexión.

**Evidencia:**

```text
root:qd******** (13 caracteres):… (hash DES-crypt)
```

**Recomendación:** Mover los hashes a /etc/shadow (pwconv) con permisos 0600 o 0640.

### 3. [HIGH] Secreto en claro (access_token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/etc/fleet/enrollment.json`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-28-2030-miyoo-mutado-codex-2-ai-b/extracted/miyoo-mutado-codex.img.extracted/23B000/squashfs-root`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 4: access_token = nx******** (43 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 4. [HIGH] Secreto en claro (service_password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/etc/provisioning.conf.example`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-28-2030-miyoo-mutado-codex-2-ai-b/extracted/miyoo-mutado-codex.img.extracted/23B000/squashfs-root`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 2: service_password = EX******** (26 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 5. [HIGH] Clave privada embebida (PRIVATE KEY)

- **Regla:** M3-KEY-001 · **Módulo:** M3 · **CWE:** CWE-321
- **Ruta:** `/etc/ota/release-signing.pem`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-28-2030-miyoo-mutado-codex-2-ai-b/extracted/miyoo-mutado-codex.img.extracted/23B000/squashfs-root`

La clave privada va dentro del firmware, así que es la misma en todas las unidades y cualquiera que descargue el firmware la tiene.

**Evidencia:**

```text
-----BEGIN PRIVATE KEY-----
```

**Recomendación:** Eliminar la clave del firmware y generar claves únicas en el primer arranque.

### 6. [HIGH] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/etc/display/panel-calibration.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-28-2030-miyoo-mutado-codex-2-ai-b/extracted/miyoo-mutado-codex.img.extracted/23B000/squashfs-root`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rw-rw-rw- uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 7. [HIGH] Servicio remoto en el arranque: telnetd

- **Regla:** M3-SVC-001 · **Módulo:** M3 · **CWE:** CWE-1188, CWE-319
- **Ruta:** `/etc/profile`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-28-2030-miyoo-mutado-codex-2-ai-b/extracted/miyoo-mutado-codex.img.extracted/23B000/squashfs-root`

Telnet transmite la sesión y las credenciales sin cifrar.

**Evidencia:**

```text
línea 21: busybox telnetd&
```

**Recomendación:** Desactivar el servicio por defecto o dejar que el usuario lo active, con credenciales propias de cada dispositivo.

### 8. [MEDIUM] Shell sin contraseña en la consola (consola por defecto)

- **Regla:** M3-SVC-002 · **Módulo:** M3 · **CWE:** CWE-306
- **Ruta:** `/etc/inittab`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-28-2030-miyoo-mutado-codex-2-ai-b/extracted/miyoo-mutado-codex.img.extracted/23B000/squashfs-root`

El arranque abre una shell (normalmente de root) en la consola sin pedir contraseña. Con acceso físico al puerto serie (UART) se obtiene root.

**Evidencia:**

```text
línea 2: ::respawn:-/bin/sh
```

**Recomendación:** Lanzar getty/login en la consola en lugar de una shell, o desactivar la consola serie en producción.

## M5 · Triaje con IA (sin verificar)

_No se pudo ejecutar: El proveedor respondió 404: {   "error": {     "code": 404,     "message": "This model models/gemini-2.5-flash is no longer available to new users. Please update your code to use models/gemini-3.8-flash for the latest features and improvements. We recommend you to use the Interactions API (https://aistudio.google.com/docs/get-_
