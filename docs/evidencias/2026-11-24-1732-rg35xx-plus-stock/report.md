# Informe FirmScope

Generado: 2026-11-24T16:36:55+00:00 · FirmScope 0.1.0

## Entrada

| Campo | Valor |
|---|---|
| path | `/home/ivan/firmware/rg35xx_sd.img` |
| kind | `image` |
| file_type | `imagen de disco (GPT)` |
| size | `15634268160` |
| md5 | `9ec3de130d19b0e733e51411ca560ad6` |
| sha256 | `dd2bee30d78630099771e72c012660b09dc7b6729f09417d84618da9ca0d35ae` |

## Extracción

Imagen de disco: se leyó la tabla de particiones y se extrajeron solo las particiones Linux, sin binwalk.

| Partición | Nombre | Inicio (bytes) | Tamaño | Sistema de ficheros | Acción |
|---|---|---|---|---|---|
| p1 | Roms | 37748736 | 2,048 MiB | vfat | omitida (vfat: no es un sistema de ficheros Linux) |
| p2 | boot-resource | 2185232384 | 32 MiB | vfat | omitida (vfat: no es un sistema de ficheros Linux) |
| p3 | env | 2218786816 | 16 MiB | desconocido | omitida (desconocido: no es un sistema de ficheros Linux) |
| p4 | boot | 2235564032 | 64 MiB | android-boot | omitida (android-boot: no es un sistema de ficheros Linux) |
| p5 | rootfs | 2302672896 | 7,168 MiB | ext2/3/4 | extraída |
| p6 | appfs | 9818865664 | 4,096 MiB | ext2/3/4 | extraída |
| p7 | UDISK | 14113832960 | 1,299 MiB | ext2/3/4 | extraída |

- Comando: `/usr/sbin/debugfs -c -R rdump / . /home/ivan/firmware/rg35xx_sd.img?offset=2302672896`
- Comando: `/usr/sbin/debugfs -c -R rdump / . /home/ivan/firmware/rg35xx_sd.img?offset=9818865664`
- Comando: `/usr/sbin/debugfs -c -R rdump / . /home/ivan/firmware/rg35xx_sd.img?offset=14113832960`

## Rootfs analizados

- `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`
  - Metadatos leídos con debugfs de `/home/ivan/firmware/rg35xx_sd.img (offset 0x89400000)`
  - 93315 entradas, 14623 enlaces simbólicos

## Resumen

| Severidad | Hallazgos |
|---|---|
| critical | 0 |
| high | 55 |
| medium | 55 |
| low | 9 |
| info | 1 |
| **total** | **120** |

## Hallazgos

| # | Severidad | Regla | Módulo | Ruta | Título |
|---|---|---|---|---|---|
| 1 | high | M3-CRED-002 | M3 | `/etc/hostapd/hostapd.conf` | Secreto en claro (wpa_passphrase) |
| 2 | high | M3-CRED-002 | M3 | `/etc/ssl/openssl.cnf` | Secreto en claro (secret) |
| 3 | high | M3-KEY-001 | M3 | `/etc/ssh/ssh_host_ecdsa_key` | Clave privada embebida (OPENSSH PRIVATE KEY) |
| 4 | high | M3-KEY-001 | M3 | `/etc/ssh/ssh_host_ed25519_key` | Clave privada embebida (OPENSSH PRIVATE KEY) |
| 5 | high | M3-KEY-001 | M3 | `/etc/ssh/ssh_host_rsa_key` | Clave privada embebida (OPENSSH PRIVATE KEY) |
| 6 | high | M3-KEY-001 | M3 | `/usr/lib/aarch64-linux-gnu/libgnutls.so.30.31.0` | Clave privada embebida (DSA PRIVATE KEY, EC PRIVATE KEY, PRIVATE KEY, RSA PRIVATE KEY) |
| 7 | high | M3-PERM-002 | M3 | `/etc/chatscripts` | Directorio escribible por todos |
| 8 | high | M3-PERM-002 | M3 | `/etc/chatscripts/gprs` | Fichero escribible por todos |
| 9 | high | M3-PERM-002 | M3 | `/etc/chatscripts/pap` | Fichero escribible por todos |
| 10 | high | M3-PERM-002 | M3 | `/etc/chatscripts/provider` | Fichero escribible por todos |
| 11 | high | M3-PERM-002 | M3 | `/etc/polkit-1/localauthority` | Directorio escribible por todos |
| 12 | high | M3-PERM-002 | M3 | `/etc/polkit-1/localauthority/10-vendor.d` | Directorio escribible por todos |
| 13 | high | M3-PERM-002 | M3 | `/etc/polkit-1/localauthority/20-org.d` | Directorio escribible por todos |
| 14 | high | M3-PERM-002 | M3 | `/etc/polkit-1/localauthority/30-site.d` | Directorio escribible por todos |
| 15 | high | M3-PERM-002 | M3 | `/etc/polkit-1/localauthority/50-local.d` | Directorio escribible por todos |
| 16 | high | M3-PERM-002 | M3 | `/etc/polkit-1/localauthority/90-mandatory.d` | Directorio escribible por todos |
| 17 | high | M3-PERM-002 | M3 | `/etc/ppp/peers` | Directorio escribible por todos |
| 18 | high | M3-PERM-002 | M3 | `/etc/ppp/peers/provider` | Fichero escribible por todos |
| 19 | high | M3-PERM-002 | M3 | `/etc/ssl/private` | Directorio escribible por todos |
| 20 | high | M3-PERM-002 | M3 | `/mnt/mod/ctrl/RA_launch.sh` | Script o biblioteca escribible por todos |
| 21 | high | M3-PERM-002 | M3 | `/mnt/mod/ctrl/autocore.sh` | Script o biblioteca escribible por todos |
| 22 | high | M3-PERM-002 | M3 | `/mnt/mod/ctrl/bezels.sh` | Script o biblioteca escribible por todos |
| 23 | high | M3-PERM-002 | M3 | `/mnt/mod/ctrl/pwr_new.sh` | Script o biblioteca escribible por todos |
| 24 | high | M3-PERM-002 | M3 | `/mnt/mod/ctrl/random.sh` | Script o biblioteca escribible por todos |
| 25 | high | M3-PERM-002 | M3 | `/mnt/mod/ctrl/shaders.sh` | Script o biblioteca escribible por todos |
| 26 | high | M3-PERM-002 | M3 | `/mnt/mod/update/mod/graphic.py` | Script o biblioteca escribible por todos |
| 27 | high | M3-PERM-002 | M3 | `/mnt/mod/update/mod/input.py` | Script o biblioteca escribible por todos |
| 28 | high | M3-PERM-002 | M3 | `/mnt/mod/update/mod/language.py` | Script o biblioteca escribible por todos |
| 29 | high | M3-PERM-002 | M3 | `/mnt/mod/update/mod/main.py` | Script o biblioteca escribible por todos |
| 30 | high | M3-PERM-002 | M3 | `/mnt/mod/update/mod/update.py` | Script o biblioteca escribible por todos |
| 31 | high | M3-PERM-002 | M3 | `/mnt/mod/update/update.sh` | Script o biblioteca escribible por todos |
| 32 | high | M3-PERM-002 | M3 | `/root` | Directorio escribible por todos |
| 33 | high | M3-PERM-002 | M3 | `/root/.bash_history` | Fichero escribible por todos |
| 34 | high | M3-PERM-002 | M3 | `/root/.bashrc` | Fichero escribible por todos |
| 35 | high | M3-PERM-002 | M3 | `/root/.profile` | Fichero escribible por todos |
| 36 | high | M3-PERM-002 | M3 | `/root/.viminfo` | Fichero escribible por todos |
| 37 | high | M3-PERM-002 | M3 | `/usr/bin/evtest` | Fichero escribible por todos |
| 38 | high | M3-PERM-002 | M3 | `/usr/bin/mpv` | Fichero escribible por todos |
| 39 | high | M3-PERM-002 | M3 | `/usr/bin/unzip` | Fichero escribible por todos |
| 40 | high | M3-PERM-002 | M3 | `/usr/bin/zip` | Fichero escribible por todos |
| 41 | high | M3-PERM-002 | M3 | `/usr/lib/aarch64-linux-gnu/libjpeg.so.62` | Fichero escribible por todos |
| 42 | high | M3-PERM-002 | M3 | `/usr/lib/libass.so.9` | Fichero escribible por todos |
| 43 | high | M3-PERM-002 | M3 | `/usr/lib/libavcodec.so.58` | Fichero escribible por todos |
| 44 | high | M3-PERM-002 | M3 | `/usr/lib/libavdevice.so.58` | Fichero escribible por todos |
| 45 | high | M3-PERM-002 | M3 | `/usr/lib/libavfilter.so.7` | Fichero escribible por todos |
| 46 | high | M3-PERM-002 | M3 | `/usr/lib/libavformat.so.58` | Fichero escribible por todos |
| 47 | high | M3-PERM-002 | M3 | `/usr/lib/libavutil.so.56` | Fichero escribible por todos |
| 48 | high | M3-PERM-002 | M3 | `/usr/lib/libcrypto.so.1.1` | Fichero escribible por todos |
| 49 | high | M3-PERM-002 | M3 | `/usr/lib/libdav1d.so.6` | Fichero escribible por todos |
| 50 | high | M3-PERM-002 | M3 | `/usr/lib/libluajit-5.1.so.2` | Fichero escribible por todos |
| 51 | high | M3-PERM-002 | M3 | `/usr/lib/libspeex.so.1` | Fichero escribible por todos |
| 52 | high | M3-PERM-002 | M3 | `/usr/lib/libssl.so.1.1` | Fichero escribible por todos |
| 53 | high | M3-PERM-002 | M3 | `/usr/lib/libswresample.so.3` | Fichero escribible por todos |
| 54 | high | M3-PERM-002 | M3 | `/usr/lib/libswscale.so.5` | Fichero escribible por todos |
| 55 | high | M3-PERM-002 | M3 | `/usr/lib/modules` | Directorio escribible por todos |
| 56 | medium | M3-PERM-001 | M3 | `/usr/lib/openssh/ssh-keysign` | Binario setuid: ssh-keysign |
| 57 | medium | M3-PERM-001 | M3 | `/usr/lib/snapd/snap-confine` | Binario setuid: snap-confine |
| 58 | medium | M3-PERM-002 | M3 | `/emuelec` | Directorio escribible por todos |
| 59 | medium | M3-PERM-002 | M3 | `/emuelec/configs` | Directorio escribible por todos |
| 60 | medium | M3-PERM-002 | M3 | `/emuelec/configs/gptokeyb` | Directorio escribible por todos |
| 61 | medium | M3-PERM-002 | M3 | `/emuelec/configs/gptokeyb/default.gptk` | Fichero escribible por todos |
| 62 | medium | M3-PERM-002 | M3 | `/emuelec/configs/gptokeyb/solarus-run.gptk` | Fichero escribible por todos |
| 63 | medium | M3-PERM-002 | M3 | `/emuelec/saturn` | Directorio escribible por todos |
| 64 | medium | M3-PERM-002 | M3 | `/emuelec/saturn/input.cfg` | Fichero escribible por todos |
| 65 | medium | M3-PERM-002 | M3 | `/mnt` | Directorio escribible por todos |
| 66 | medium | M3-PERM-002 | M3 | `/mnt/mod/ctrl/apps` | Fichero escribible por todos |
| 67 | medium | M3-PERM-002 | M3 | `/mnt/mod/ctrl/autostart` | Fichero escribible por todos |
| 68 | medium | M3-PERM-002 | M3 | `/mnt/mod/ctrl/configs` | Directorio escribible por todos |
| 69 | medium | M3-PERM-002 | M3 | `/mnt/mod/ctrl/joy` | Fichero escribible por todos |
| 70 | medium | M3-PERM-002 | M3 | `/mnt/mod/ctrl/joyguid` | Fichero escribible por todos |
| 71 | medium | M3-PERM-002 | M3 | `/mnt/mod/ctrl/lastgame` | Fichero escribible por todos |
| 72 | medium | M3-PERM-002 | M3 | `/mnt/mod/ctrl/load` | Fichero escribible por todos |
| 73 | medium | M3-PERM-002 | M3 | `/mnt/mod/ctrl/ndscheat` | Fichero escribible por todos |
| 74 | medium | M3-PERM-002 | M3 | `/mnt/mod/ctrl/printstr` | Fichero escribible por todos |
| 75 | medium | M3-PERM-002 | M3 | `/mnt/mod/ctrl/res` | Directorio escribible por todos |
| 76 | medium | M3-PERM-002 | M3 | `/mnt/mod/ctrl/spy` | Fichero escribible por todos |
| 77 | medium | M3-PERM-002 | M3 | `/mnt/mod/ctrl/sw` | Fichero escribible por todos |
| 78 | medium | M3-PERM-002 | M3 | `/mnt/mod/ctrl/tips` | Fichero escribible por todos |
| 79 | medium | M3-PERM-002 | M3 | `/mnt/mod/ctrl/unzip` | Fichero escribible por todos |
| 80 | medium | M3-PERM-002 | M3 | `/mnt/mod/ctrl/volumeCtrl.dge` | Fichero escribible por todos |
| 81 | medium | M3-PERM-002 | M3 | `/mnt/mod/ctrl/zip` | Fichero escribible por todos |
| 82 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod` | Directorio escribible por todos |
| 83 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/__pycache__` | Directorio escribible por todos |
| 84 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/__pycache__/graphic.cpython-310.pyc` | Fichero escribible por todos |
| 85 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/__pycache__/input.cpython-310.pyc` | Fichero escribible por todos |
| 86 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/__pycache__/language.cpython-310.pyc` | Fichero escribible por todos |
| 87 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/__pycache__/main.cpython-310.pyc` | Fichero escribible por todos |
| 88 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/__pycache__/update.cpython-310.pyc` | Fichero escribible por todos |
| 89 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/data` | Directorio escribible por todos |
| 90 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/data/35.dep` | Fichero escribible por todos |
| 91 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/data/Roms.dep` | Fichero escribible por todos |
| 92 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/data/apps.dep` | Fichero escribible por todos |
| 93 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/data/hdmi.dep` | Fichero escribible por todos |
| 94 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/data/mnt.dep` | Fichero escribible por todos |
| 95 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/data/psp.dep` | Fichero escribible por todos |
| 96 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/data/shader.dep` | Fichero escribible por todos |
| 97 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/data/usr.dep` | Fichero escribible por todos |
| 98 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/lang` | Directorio escribible por todos |
| 99 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/lang/de_DE.json` | Fichero escribible por todos |
| 100 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/lang/en_US.json` | Fichero escribible por todos |
| 101 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/lang/es_LA.json` | Fichero escribible por todos |
| 102 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/lang/fr_FR.json` | Fichero escribible por todos |
| 103 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/lang/ja_JP.json` | Fichero escribible por todos |
| 104 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/lang/ko_KR.json` | Fichero escribible por todos |
| 105 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/lang/pt_BR.json` | Fichero escribible por todos |
| 106 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/lang/ru_RU.json` | Fichero escribible por todos |
| 107 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/lang/zh_CN.json` | Fichero escribible por todos |
| 108 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/lang/zh_TW.json` | Fichero escribible por todos |
| 109 | medium | M3-SVC-001 | M3 | `/etc/init.d/ssh` | Servicio remoto en el arranque: sshd |
| 110 | medium | M3-SVC-001 | M3 | `/etc/systemd/system/multi-user.target.wants/ssh.service` | Servicio remoto habilitado en systemd: ssh.service |
| 111 | low | M3-KEY-001 | M3 | `/usr/lib/python3/dist-packages/Cryptodome/SelfTest/Cipher/test_pkcs1_15.py` | Clave privada embebida (RSA PRIVATE KEY) |
| 112 | low | M3-KEY-001 | M3 | `/usr/lib/python3/dist-packages/Cryptodome/SelfTest/PublicKey/test_import_DSA.py` | Clave privada embebida (DSA PRIVATE KEY, ENCRYPTED PRIVATE KEY, PRIVATE KEY) |
| 113 | low | M3-KEY-001 | M3 | `/usr/lib/python3/dist-packages/Cryptodome/SelfTest/PublicKey/test_import_ECC.py` | Clave privada embebida (EC PRIVATE KEY) |
| 114 | low | M3-KEY-001 | M3 | `/usr/lib/python3/dist-packages/Cryptodome/SelfTest/PublicKey/test_import_RSA.py` | Clave privada embebida (ENCRYPTED PRIVATE KEY, PRIVATE KEY, RSA PRIVATE KEY) |
| 115 | low | M3-KEY-001 | M3 | `/usr/share/doc/libio-socket-ssl-perl/examples/simulate_proxy.pl` | Clave privada embebida (PRIVATE KEY) |
| 116 | low | M3-KEY-001 | M3 | `/usr/share/doc/libnet-ssleay-perl/examples/server_key.pem` | Clave privada embebida (RSA PRIVATE KEY) |
| 117 | low | M3-PERM-001 | M3 | `/usr/bin/fusermount3` | Binario setuid: fusermount3 |
| 118 | low | M3-PERM-001 | M3 | `/usr/bin/ssh-agent` | Binario setgid: ssh-agent |
| 119 | low | M3-PERM-001 | M3 | `/usr/bin/write.ul` | Binario setgid: write.ul |
| 120 | info | M3-PERM-002 | M3 | `/` | Más rutas escribibles por todos |

### 1. [HIGH] Secreto en claro (wpa_passphrase)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/etc/hostapd/hostapd.conf`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 17: wpa_passphrase = 12****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 2. [HIGH] Secreto en claro (secret)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/etc/ssl/openssl.cnf`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 351: secret = pa******** (10 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 3. [HIGH] Clave privada embebida (OPENSSH PRIVATE KEY)

- **Regla:** M3-KEY-001 · **Módulo:** M3 · **CWE:** CWE-321
- **Ruta:** `/etc/ssh/ssh_host_ecdsa_key`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

La clave privada va dentro del firmware, así que es la misma en todas las unidades y cualquiera que descargue el firmware la tiene. Si es una clave de host SSH, todas las consolas comparten identidad y se puede suplantar a cualquiera de ellas (man-in-the-middle).

**Evidencia:**

```text
-----BEGIN OPENSSH PRIVATE KEY-----
```

**Recomendación:** Eliminar la clave del firmware y generar claves únicas en el primer arranque.

### 4. [HIGH] Clave privada embebida (OPENSSH PRIVATE KEY)

- **Regla:** M3-KEY-001 · **Módulo:** M3 · **CWE:** CWE-321
- **Ruta:** `/etc/ssh/ssh_host_ed25519_key`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

La clave privada va dentro del firmware, así que es la misma en todas las unidades y cualquiera que descargue el firmware la tiene. Si es una clave de host SSH, todas las consolas comparten identidad y se puede suplantar a cualquiera de ellas (man-in-the-middle).

**Evidencia:**

```text
-----BEGIN OPENSSH PRIVATE KEY-----
```

**Recomendación:** Eliminar la clave del firmware y generar claves únicas en el primer arranque.

### 5. [HIGH] Clave privada embebida (OPENSSH PRIVATE KEY)

- **Regla:** M3-KEY-001 · **Módulo:** M3 · **CWE:** CWE-321
- **Ruta:** `/etc/ssh/ssh_host_rsa_key`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

La clave privada va dentro del firmware, así que es la misma en todas las unidades y cualquiera que descargue el firmware la tiene. Si es una clave de host SSH, todas las consolas comparten identidad y se puede suplantar a cualquiera de ellas (man-in-the-middle).

**Evidencia:**

```text
-----BEGIN OPENSSH PRIVATE KEY-----
```

**Recomendación:** Eliminar la clave del firmware y generar claves únicas en el primer arranque.

### 6. [HIGH] Clave privada embebida (DSA PRIVATE KEY, EC PRIVATE KEY, PRIVATE KEY, RSA PRIVATE KEY)

- **Regla:** M3-KEY-001 · **Módulo:** M3 · **CWE:** CWE-321
- **Ruta:** `/usr/lib/aarch64-linux-gnu/libgnutls.so.30.31.0`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

La clave privada va dentro del firmware, así que es la misma en todas las unidades y cualquiera que descargue el firmware la tiene.

**Evidencia:**

```text
-----BEGIN DSA PRIVATE KEY----- / -----BEGIN EC PRIVATE KEY----- / -----BEGIN PRIVATE KEY----- / -----BEGIN RSA PRIVATE KEY-----
```

**Recomendación:** Eliminar la clave del firmware y generar claves únicas en el primer arranque.

### 7. [HIGH] Directorio escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/etc/chatscripts`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
drwxrwsrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 8. [HIGH] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/etc/chatscripts/gprs`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 9. [HIGH] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/etc/chatscripts/pap`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 10. [HIGH] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/etc/chatscripts/provider`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 11. [HIGH] Directorio escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/etc/polkit-1/localauthority`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
drwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 12. [HIGH] Directorio escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/etc/polkit-1/localauthority/10-vendor.d`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
drwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 13. [HIGH] Directorio escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/etc/polkit-1/localauthority/20-org.d`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
drwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 14. [HIGH] Directorio escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/etc/polkit-1/localauthority/30-site.d`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
drwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 15. [HIGH] Directorio escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/etc/polkit-1/localauthority/50-local.d`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
drwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 16. [HIGH] Directorio escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/etc/polkit-1/localauthority/90-mandatory.d`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
drwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 17. [HIGH] Directorio escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/etc/ppp/peers`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
drwxrwsrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 18. [HIGH] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/etc/ppp/peers/provider`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 19. [HIGH] Directorio escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/etc/ssl/private`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
drwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 20. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/ctrl/RA_launch.sh`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 21. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/ctrl/autocore.sh`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 22. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/ctrl/bezels.sh`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 23. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/ctrl/pwr_new.sh`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 24. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/ctrl/random.sh`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 25. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/ctrl/shaders.sh`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 26. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/graphic.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 27. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/input.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 28. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/language.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 29. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/main.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 30. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/update.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 31. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/update.sh`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 32. [HIGH] Directorio escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/root`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
drwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 33. [HIGH] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/root/.bash_history`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 34. [HIGH] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/root/.bashrc`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 35. [HIGH] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/root/.profile`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 36. [HIGH] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/root/.viminfo`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 37. [HIGH] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/usr/bin/evtest`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 38. [HIGH] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/usr/bin/mpv`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 39. [HIGH] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/usr/bin/unzip`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 40. [HIGH] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/usr/bin/zip`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 41. [HIGH] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/usr/lib/aarch64-linux-gnu/libjpeg.so.62`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 42. [HIGH] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/usr/lib/libass.so.9`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 43. [HIGH] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/usr/lib/libavcodec.so.58`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 44. [HIGH] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/usr/lib/libavdevice.so.58`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 45. [HIGH] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/usr/lib/libavfilter.so.7`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 46. [HIGH] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/usr/lib/libavformat.so.58`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 47. [HIGH] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/usr/lib/libavutil.so.56`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 48. [HIGH] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/usr/lib/libcrypto.so.1.1`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 49. [HIGH] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/usr/lib/libdav1d.so.6`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 50. [HIGH] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/usr/lib/libluajit-5.1.so.2`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 51. [HIGH] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/usr/lib/libspeex.so.1`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 52. [HIGH] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/usr/lib/libssl.so.1.1`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 53. [HIGH] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/usr/lib/libswresample.so.3`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 54. [HIGH] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/usr/lib/libswscale.so.5`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 55. [HIGH] Directorio escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/usr/lib/modules`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
drwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 56. [MEDIUM] Binario setuid: ssh-keysign

- **Regla:** M3-PERM-001 · **Módulo:** M3 · **CWE:** CWE-250
- **Ruta:** `/usr/lib/openssh/ssh-keysign`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

ssh-keysign se ejecuta con los privilegios de su propietario (setuid).

**Evidencia:**

```text
-rwsr-xr-x uid=0 gid=0
```

**Recomendación:** Quitar el bit (chmod u-s / g-s) salvo que sea imprescindible; en BusyBox, usar FEATURE_SUID con busybox.conf o binarios separados.

### 57. [MEDIUM] Binario setuid: snap-confine

- **Regla:** M3-PERM-001 · **Módulo:** M3 · **CWE:** CWE-250
- **Ruta:** `/usr/lib/snapd/snap-confine`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

snap-confine se ejecuta con los privilegios de su propietario (setuid).

**Evidencia:**

```text
-rwsr-xr-x uid=0 gid=0
```

**Recomendación:** Quitar el bit (chmod u-s / g-s) salvo que sea imprescindible; en BusyBox, usar FEATURE_SUID con busybox.conf o binarios separados.

### 58. [MEDIUM] Directorio escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/emuelec`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
drwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 59. [MEDIUM] Directorio escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/emuelec/configs`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
drwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 60. [MEDIUM] Directorio escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/emuelec/configs/gptokeyb`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
drwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 61. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/emuelec/configs/gptokeyb/default.gptk`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 62. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/emuelec/configs/gptokeyb/solarus-run.gptk`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 63. [MEDIUM] Directorio escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/emuelec/saturn`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
drwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 64. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/emuelec/saturn/input.cfg`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=65534 gid=65534
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 65. [MEDIUM] Directorio escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
drwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 66. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/ctrl/apps`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 67. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/ctrl/autostart`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 68. [MEDIUM] Directorio escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/ctrl/configs`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
drwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 69. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/ctrl/joy`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 70. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/ctrl/joyguid`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 71. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/ctrl/lastgame`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 72. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/ctrl/load`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 73. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/ctrl/ndscheat`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 74. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/ctrl/printstr`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 75. [MEDIUM] Directorio escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/ctrl/res`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
drwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 76. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/ctrl/spy`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 77. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/ctrl/sw`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 78. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/ctrl/tips`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 79. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/ctrl/unzip`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 80. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/ctrl/volumeCtrl.dge`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 81. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/ctrl/zip`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 82. [MEDIUM] Directorio escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
drwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 83. [MEDIUM] Directorio escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/__pycache__`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
drwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 84. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/__pycache__/graphic.cpython-310.pyc`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 85. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/__pycache__/input.cpython-310.pyc`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 86. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/__pycache__/language.cpython-310.pyc`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 87. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/__pycache__/main.cpython-310.pyc`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 88. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/__pycache__/update.cpython-310.pyc`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 89. [MEDIUM] Directorio escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/data`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
drwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 90. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/data/35.dep`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 91. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/data/Roms.dep`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 92. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/data/apps.dep`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 93. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/data/hdmi.dep`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 94. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/data/mnt.dep`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 95. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/data/psp.dep`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 96. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/data/shader.dep`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 97. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/data/usr.dep`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 98. [MEDIUM] Directorio escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/lang`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
drwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 99. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/lang/de_DE.json`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 100. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/lang/en_US.json`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 101. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/lang/es_LA.json`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 102. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/lang/fr_FR.json`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 103. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/lang/ja_JP.json`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 104. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/lang/ko_KR.json`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 105. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/lang/pt_BR.json`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 106. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/lang/ru_RU.json`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 107. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/lang/zh_CN.json`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 108. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/lang/zh_TW.json`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 109. [MEDIUM] Servicio remoto en el arranque: sshd

- **Regla:** M3-SVC-001 · **Módulo:** M3 · **CWE:** CWE-1188, CWE-319
- **Ruta:** `/etc/init.d/ssh`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

Servidor SSH expuesto: el riesgo depende de las credenciales y claves de host.

**Evidencia:**

```text
línea 16: test -x /usr/sbin/sshd || exit 0
```

**Recomendación:** Desactivar el servicio por defecto o dejar que el usuario lo active, con credenciales propias de cada dispositivo.

### 110. [MEDIUM] Servicio remoto habilitado en systemd: ssh.service

- **Regla:** M3-SVC-001 · **Módulo:** M3 · **CWE:** CWE-1188, CWE-319
- **Ruta:** `/etc/systemd/system/multi-user.target.wants/ssh.service`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

Servidor SSH expuesto: el riesgo depende de las credenciales y claves de host.

**Evidencia:**

```text
/etc/systemd/system/multi-user.target.wants/ssh.service -> /lib/systemd/system/ssh.service
```

**Recomendación:** Deshabilitar la unidad (systemctl disable) en la imagen de fábrica.

### 111. [LOW] Clave privada embebida (RSA PRIVATE KEY)

- **Regla:** M3-KEY-001 · **Módulo:** M3 · **CWE:** CWE-321
- **Ruta:** `/usr/lib/python3/dist-packages/Cryptodome/SelfTest/Cipher/test_pkcs1_15.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

La clave privada va dentro del firmware, así que es la misma en todas las unidades y cualquiera que descargue el firmware la tiene. La ruta sugiere que es una clave de ejemplo o de tests.

**Evidencia:**

```text
-----BEGIN RSA PRIVATE KEY-----
```

**Recomendación:** Eliminar la clave del firmware y generar claves únicas en el primer arranque.

### 112. [LOW] Clave privada embebida (DSA PRIVATE KEY, ENCRYPTED PRIVATE KEY, PRIVATE KEY)

- **Regla:** M3-KEY-001 · **Módulo:** M3 · **CWE:** CWE-321
- **Ruta:** `/usr/lib/python3/dist-packages/Cryptodome/SelfTest/PublicKey/test_import_DSA.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

La clave privada va dentro del firmware, así que es la misma en todas las unidades y cualquiera que descargue el firmware la tiene. La clave está cifrada; el riesgo depende de la robustez de la contraseña. La ruta sugiere que es una clave de ejemplo o de tests.

**Evidencia:**

```text
-----BEGIN DSA PRIVATE KEY----- / -----BEGIN ENCRYPTED PRIVATE KEY----- / -----BEGIN PRIVATE KEY-----
```

**Recomendación:** Eliminar la clave del firmware y generar claves únicas en el primer arranque.

### 113. [LOW] Clave privada embebida (EC PRIVATE KEY)

- **Regla:** M3-KEY-001 · **Módulo:** M3 · **CWE:** CWE-321
- **Ruta:** `/usr/lib/python3/dist-packages/Cryptodome/SelfTest/PublicKey/test_import_ECC.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

La clave privada va dentro del firmware, así que es la misma en todas las unidades y cualquiera que descargue el firmware la tiene. La ruta sugiere que es una clave de ejemplo o de tests.

**Evidencia:**

```text
-----BEGIN EC PRIVATE KEY-----
```

**Recomendación:** Eliminar la clave del firmware y generar claves únicas en el primer arranque.

### 114. [LOW] Clave privada embebida (ENCRYPTED PRIVATE KEY, PRIVATE KEY, RSA PRIVATE KEY)

- **Regla:** M3-KEY-001 · **Módulo:** M3 · **CWE:** CWE-321
- **Ruta:** `/usr/lib/python3/dist-packages/Cryptodome/SelfTest/PublicKey/test_import_RSA.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

La clave privada va dentro del firmware, así que es la misma en todas las unidades y cualquiera que descargue el firmware la tiene. La clave está cifrada; el riesgo depende de la robustez de la contraseña. La ruta sugiere que es una clave de ejemplo o de tests.

**Evidencia:**

```text
-----BEGIN ENCRYPTED PRIVATE KEY----- / -----BEGIN PRIVATE KEY----- / -----BEGIN RSA PRIVATE KEY-----
```

**Recomendación:** Eliminar la clave del firmware y generar claves únicas en el primer arranque.

### 115. [LOW] Clave privada embebida (PRIVATE KEY)

- **Regla:** M3-KEY-001 · **Módulo:** M3 · **CWE:** CWE-321
- **Ruta:** `/usr/share/doc/libio-socket-ssl-perl/examples/simulate_proxy.pl`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

La clave privada va dentro del firmware, así que es la misma en todas las unidades y cualquiera que descargue el firmware la tiene. La ruta sugiere que es una clave de ejemplo o de tests.

**Evidencia:**

```text
-----BEGIN PRIVATE KEY-----
```

**Recomendación:** Eliminar la clave del firmware y generar claves únicas en el primer arranque.

### 116. [LOW] Clave privada embebida (RSA PRIVATE KEY)

- **Regla:** M3-KEY-001 · **Módulo:** M3 · **CWE:** CWE-321
- **Ruta:** `/usr/share/doc/libnet-ssleay-perl/examples/server_key.pem`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

La clave privada va dentro del firmware, así que es la misma en todas las unidades y cualquiera que descargue el firmware la tiene. La clave está cifrada; el riesgo depende de la robustez de la contraseña. La ruta sugiere que es una clave de ejemplo o de tests.

**Evidencia:**

```text
-----BEGIN RSA PRIVATE KEY-----
```

**Recomendación:** Eliminar la clave del firmware y generar claves únicas en el primer arranque.

### 117. [LOW] Binario setuid: fusermount3

- **Regla:** M3-PERM-001 · **Módulo:** M3 · **CWE:** CWE-250
- **Ruta:** `/usr/bin/fusermount3`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

fusermount3 se ejecuta con los privilegios de su propietario (setuid).

**Evidencia:**

```text
-rwsr-xr-x uid=0 gid=0
```

**Recomendación:** Quitar el bit (chmod u-s / g-s) salvo que sea imprescindible; en BusyBox, usar FEATURE_SUID con busybox.conf o binarios separados.

### 118. [LOW] Binario setgid: ssh-agent

- **Regla:** M3-PERM-001 · **Módulo:** M3 · **CWE:** CWE-250
- **Ruta:** `/usr/bin/ssh-agent`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

ssh-agent se ejecuta con los privilegios de su propietario (setgid).

**Evidencia:**

```text
-rwxr-sr-x uid=0 gid=112
```

**Recomendación:** Quitar el bit (chmod u-s / g-s) salvo que sea imprescindible; en BusyBox, usar FEATURE_SUID con busybox.conf o binarios separados.

### 119. [LOW] Binario setgid: write.ul

- **Regla:** M3-PERM-001 · **Módulo:** M3 · **CWE:** CWE-250
- **Ruta:** `/usr/bin/write.ul`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

write.ul se ejecuta con los privilegios de su propietario (setgid).

**Evidencia:**

```text
-rwxr-sr-x uid=0 gid=0
```

**Recomendación:** Quitar el bit (chmod u-s / g-s) salvo que sea imprescindible; en BusyBox, usar FEATURE_SUID con busybox.conf o binarios separados.

### 120. [INFO] Más rutas escribibles por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1732-rg35xx-plus-stock/extracted/p5-rootfs`

**Evidencia:**

```text
179 rutas más no se muestran (límite 100); ver metadata-N.json
```
