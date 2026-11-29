# Informe FirmScope

Generado: 2026-11-28T19:53:51+00:00 · FirmScope 0.1.0

## Entrada

| Campo | Valor |
|---|---|
| path | `/home/ivan/firmware/miyoo-mutado-codex-3.img` |
| kind | `image` |
| file_type | `desconocido` |
| size | `16109350` |
| md5 | `0471e1ac32aa3c955edddb9bf798876b` |
| sha256 | `6fe2afb46726d9a02de4ea7a736186ee45f01d1cd1e24b67d13d98b8cfd49018` |

## Extracción

- binwalk 3.1.0, código de salida 0
- Comando: `/home/ivan/.cargo/bin/binwalk -M -e -q -C /home/ivan/firmscope-salidas/2026-11-28-2051-miyoo-mutado-codex-3/extracted -l /home/ivan/firmscope-salidas/2026-11-28-2051-miyoo-mutado-codex-3/binwalk.json /home/ivan/firmware/miyoo-mutado-codex-3.img`

## Rootfs analizados

- `/home/ivan/firmscope-salidas/2026-11-28-2051-miyoo-mutado-codex-3/extracted/miyoo-mutado-codex-3.img.extracted/23B000/squashfs-root`
  - Metadatos leídos con unsquashfs de `/home/ivan/firmscope-salidas/2026-11-28-2051-miyoo-mutado-codex-3/extracted/miyoo-mutado-codex-3.img (offset 0x23b000)`
  - 529 entradas, 367 enlaces simbólicos

## Resumen

| Severidad | Hallazgos |
|---|---|
| critical | 1 |
| high | 4 |
| medium | 2 |
| low | 0 |
| info | 0 |
| **total** | **7** |

## Hallazgos

| # | Severidad | Regla | Módulo | Ruta | Título |
|---|---|---|---|---|---|
| 1 | critical | M3-SVC-001 | M3 | `/etc/init.d/rcS` | Telnet sin autenticación en el arranque: telnetd -l sh |
| 2 | high | M3-CRED-001 | M3 | `/etc/passwd` | Hash de contraseña en /etc/passwd (legible por todos): root |
| 3 | high | M3-CRED-002 | M3 | `/appconfigs/cloud/vault.ini` | Secreto en claro (access_token) |
| 4 | high | M3-KEY-001 | M3 | `/vendor/provisioning/ota/release-ed25519.pem` | Clave privada embebida (PRIVATE KEY) |
| 5 | high | M3-SVC-001 | M3 | `/etc/profile` | Servicio remoto en el arranque: telnetd |
| 6 | medium | M3-PERM-002 | M3 | `/config/input/calibration.ini` | Fichero escribible por todos |
| 7 | medium | M3-SVC-002 | M3 | `/etc/inittab` | Shell sin contraseña en la consola (consola por defecto) |

### 1. [CRITICAL] Telnet sin autenticación en el arranque: telnetd -l sh

- **Regla:** M3-SVC-001 · **Módulo:** M3 · **CWE:** CWE-1188, CWE-319
- **Ruta:** `/etc/init.d/rcS`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-28-2051-miyoo-mutado-codex-3/extracted/miyoo-mutado-codex-3.img.extracted/23B000/squashfs-root`

telnetd lanza directamente una shell (normalmente de root) sin pedir usuario ni contraseña: cualquiera en la misma red obtiene root (CWE-306).

**Evidencia:**

```text
línea 12: telnetd -l sh
```

**Recomendación:** Desactivar el servicio por defecto o dejar que el usuario lo active, con credenciales propias de cada dispositivo.

### 2. [HIGH] Hash de contraseña en /etc/passwd (legible por todos): root

- **Regla:** M3-CRED-001 · **Módulo:** M3 · **CWE:** CWE-258, CWE-916
- **Ruta:** `/etc/passwd`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-28-2051-miyoo-mutado-codex-3/extracted/miyoo-mutado-codex-3.img.extracted/23B000/squashfs-root`

/etc/passwd es legible por cualquier usuario, así que el hash se puede atacar por fuerza bruta sin conexión.

**Evidencia:**

```text
root:qd******** (13 caracteres):… (hash DES-crypt)
```

**Recomendación:** Mover los hashes a /etc/shadow (pwconv) con permisos 0600 o 0640.

### 3. [HIGH] Secreto en claro (access_token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/appconfigs/cloud/vault.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-28-2051-miyoo-mutado-codex-3/extracted/miyoo-mutado-codex-3.img.extracted/23B000/squashfs-root`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 7: access_token = ps******** (44 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 4. [HIGH] Clave privada embebida (PRIVATE KEY)

- **Regla:** M3-KEY-001 · **Módulo:** M3 · **CWE:** CWE-321
- **Ruta:** `/vendor/provisioning/ota/release-ed25519.pem`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-28-2051-miyoo-mutado-codex-3/extracted/miyoo-mutado-codex-3.img.extracted/23B000/squashfs-root`

La clave privada va dentro del firmware, así que es la misma en todas las unidades y cualquiera que descargue el firmware la tiene.

**Evidencia:**

```text
-----BEGIN PRIVATE KEY-----
```

**Recomendación:** Eliminar la clave del firmware y generar claves únicas en el primer arranque.

### 5. [HIGH] Servicio remoto en el arranque: telnetd

- **Regla:** M3-SVC-001 · **Módulo:** M3 · **CWE:** CWE-1188, CWE-319
- **Ruta:** `/etc/profile`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-28-2051-miyoo-mutado-codex-3/extracted/miyoo-mutado-codex-3.img.extracted/23B000/squashfs-root`

Telnet transmite la sesión y las credenciales sin cifrar.

**Evidencia:**

```text
línea 21: busybox telnetd&
```

**Recomendación:** Desactivar el servicio por defecto o dejar que el usuario lo active, con credenciales propias de cada dispositivo.

### 6. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/config/input/calibration.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-28-2051-miyoo-mutado-codex-3/extracted/miyoo-mutado-codex-3.img.extracted/23B000/squashfs-root`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rw-rw-rw- uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 7. [MEDIUM] Shell sin contraseña en la consola (consola por defecto)

- **Regla:** M3-SVC-002 · **Módulo:** M3 · **CWE:** CWE-306
- **Ruta:** `/etc/inittab`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-28-2051-miyoo-mutado-codex-3/extracted/miyoo-mutado-codex-3.img.extracted/23B000/squashfs-root`

El arranque abre una shell (normalmente de root) en la consola sin pedir contraseña. Con acceso físico al puerto serie (UART) se obtiene root.

**Evidencia:**

```text
línea 2: ::respawn:-/bin/sh
```

**Recomendación:** Lanzar getty/login en la consola en lugar de una shell, o desactivar la consola serie en producción.

## M5 · Triaje con IA (sin verificar)

Modelo: gemini (gemini-3.8-flash). Se enviaron 7 hallazgos y 60 de 95 ficheros candidatos, con los secretos enmascarados. La IA no cambia severidades ni hallazgos: esto es una ayuda para el analista, no una evidencia.

### Sugerencias de la revisión semántica

| Severidad sugerida | Ruta | Tipo | CWE | Explicación | Evidencia |
|---|---|---|---|---|---|
| high | `/etc/ota/stable.ini` | Permisión de downgrade de firmware | CWE-1351 | La directiva 'allow_downgrade=true' habilita la instalación de versiones anteriores del firmware, lo que permite a un atacante revertir parches de seguridad para explotar vulnerabilidades corregidas. | allow_downgrade=true |
| high | `/etc/profile` | Permisos excesivos en manejador de coredumps | CWE-732 | El script /etc/core.sh es configurado como manejador de volcados de memoria del kernel (ejecutado por root ante un fallo) pero se le asignan permisos 777. Un usuario o proceso local con bajos privilegios puede modificarlo para escalar privilegios a root provocando un fallo. | chmod 777 /etc/core.sh |
| low | `/var/log/mobile-pair.log` | Registro de información personal identificable (PII) | CWE-532 | El fichero de log almacena de forma persistente información sensible y privada del usuario (dirección de correo electrónico), facilitando la enumeración o fuga de datos personales. | owner_email=noa.rio@example.invalid |

### Prioridad de los hallazgos

| Prioridad | # | Hallazgo | ¿Falso positivo? | Explicación |
|---|---|---|---|---|
| 1 | 1 | Telnet sin autenticación en el arranque: telnetd -l sh | no | Inicia un servidor Telnet que invoca /bin/sh directamente sin solicitar autenticación, permitiendo a cualquier atacante en la red obtener acceso raíz inmediato. |
| 1 | 4 | Clave privada embebida (PRIVATE KEY) | no | Se incluye en la imagen del firmware la clave privada de firma para actualizaciones OTA (Ed25519). Si esta clave se filtra o extrae, permite a terceros generar y firmar actualizaciones maliciosas que el dispositivo aceptará. |
| 2 | 2 | Hash de contraseña en /etc/passwd (legible por todos): root | no | El hash de la contraseña de root está almacenado en /etc/passwd con algoritmo DES-crypt obsoleto, legible por cualquier proceso o usuario y trivial de descifrar por fuerza bruta. |
| 2 | 3 | Secreto en claro (access_token) | no | Token de autenticación en la nube hardcodeado en la configuración; compromete las credenciales de servicio o backend asociadas. |
| 3 | 5 | Servicio remoto en el arranque: telnetd | no | Lanza un demonio telnet adicional en segundo plano al cargar el perfil de usuario. Aunque telnetd ya se arrancaba en rcS, ejecutarlo en profile genera procesos redundantes y mantiene la superficie expuesta. |
| 3 | 7 | Shell sin contraseña en la consola (consola por defecto) | no | Configura una consola interactiva /bin/sh permanente en inittab sin solicitar login, lo que otorga acceso root inmediato a quien conecte una interfaz física/serie. |
| 4 | 6 | Fichero escribible por todos | no | Permisos globales de escritura en el archivo de calibración que podrían permitir manipulación de entradas o denegación de servicio local. |
