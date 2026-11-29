# Informe FirmScope

Generado: 2026-11-27T00:03:37+00:00 · FirmScope 0.1.0

## Entrada

| Campo | Valor |
|---|---|
| path | `/home/ivan/firmware/rg35xx_sd_post_rixelhk.img` |
| kind | `image` |
| file_type | `imagen de disco (GPT)` |
| size | `15634268160` |
| md5 | `0358de4fb846a73f6e4ad232b556ed45` |
| sha256 | `5415b95faab09f88e392169bbff4e7609556266e80e0aebe48726b9e0d8ae2ea` |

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

- Comando: `/usr/sbin/debugfs -c -R rdump / . /home/ivan/firmware/rg35xx_sd_post_rixelhk.img?offset=2302672896`
- Comando: `/usr/sbin/debugfs -c -R rdump / . /home/ivan/firmware/rg35xx_sd_post_rixelhk.img?offset=9818865664`
- Comando: `/usr/sbin/debugfs -c -R rdump / . /home/ivan/firmware/rg35xx_sd_post_rixelhk.img?offset=14113832960`

## Rootfs analizados

- `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`
  - Metadatos leídos con debugfs de `/home/ivan/firmware/rg35xx_sd_post_rixelhk.img (offset 0x89400000)`
  - 93354 entradas, 14624 enlaces simbólicos
- `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p6-appfs`
  - Partición auxiliar, analizada como montada en `/mnt/vendor`
  - Metadatos leídos con debugfs de `/home/ivan/firmware/rg35xx_sd_post_rixelhk.img (offset 0x249400000)`
  - 35005 entradas, 33 enlaces simbólicos
- `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p7-UDISK`
  - Partición auxiliar, analizada como montada en `/particion-p7-UDISK`
  - Metadatos leídos con debugfs de `/home/ivan/firmware/rg35xx_sd_post_rixelhk.img (offset 0x349400000)`
  - 11 entradas, 0 enlaces simbólicos

## Resumen

| Severidad | Hallazgos |
|---|---|
| critical | 0 |
| high | 163 |
| medium | 57 |
| low | 9 |
| info | 2 |
| **total** | **231** |

## Hallazgos

| # | Severidad | Regla | Módulo | Ruta | Título |
|---|---|---|---|---|---|
| 1 | high | M3-CRED-002 | M3 | `/etc/NetworkManager/system-connections/***.nmconnection` | Secreto en claro (psk) |
| 2 | high | M3-CRED-002 | M3 | `/etc/hostapd/hostapd.conf` | Secreto en claro (wpa_passphrase) |
| 3 | high | M3-CRED-002 | M3 | `/etc/ssl/openssl.cnf` | Secreto en claro (secret) |
| 4 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/retro/system/imame4all/catver.ini` | Secreto en claro (secretag) |
| 5 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/retro/system/imame4all/catver.ini` | Secreto en claro (secretag) |
| 6 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/retro/system/mame2003/catver.ini` | Secreto en claro (secretab) |
| 7 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/retro/system/mame2003/catver.ini` | Secreto en claro (secretag) |
| 8 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/retro/system/mame2010/cheat-origin-docs-and-credits.txt` | Secreto en claro (secretab) |
| 9 | high | M3-KEY-001 | M3 | `/etc/ssh/ssh_host_ecdsa_key` | Clave privada embebida (OPENSSH PRIVATE KEY) |
| 10 | high | M3-KEY-001 | M3 | `/etc/ssh/ssh_host_ed25519_key` | Clave privada embebida (OPENSSH PRIVATE KEY) |
| 11 | high | M3-KEY-001 | M3 | `/etc/ssh/ssh_host_rsa_key` | Clave privada embebida (OPENSSH PRIVATE KEY) |
| 12 | high | M3-KEY-001 | M3 | `/usr/lib/aarch64-linux-gnu/libgnutls.so.30.31.0` | Clave privada embebida (DSA PRIVATE KEY, EC PRIVATE KEY, PRIVATE KEY, RSA PRIVATE KEY) |
| 13 | high | M3-OTA-001 | M3 | `/mnt/mod/update/mod/main.py` | Actualización instalada sin verificar la firma |
| 14 | high | M3-OTA-001 | M3 | `/mnt/mod/update/mod/update.py` | Actualización instalada sin verificar la firma |
| 15 | high | M3-PERM-002 | M3 | `/etc/chatscripts` | Directorio escribible por todos |
| 16 | high | M3-PERM-002 | M3 | `/etc/chatscripts/gprs` | Fichero escribible por todos |
| 17 | high | M3-PERM-002 | M3 | `/etc/chatscripts/pap` | Fichero escribible por todos |
| 18 | high | M3-PERM-002 | M3 | `/etc/chatscripts/provider` | Fichero escribible por todos |
| 19 | high | M3-PERM-002 | M3 | `/etc/polkit-1/localauthority` | Directorio escribible por todos |
| 20 | high | M3-PERM-002 | M3 | `/etc/polkit-1/localauthority/10-vendor.d` | Directorio escribible por todos |
| 21 | high | M3-PERM-002 | M3 | `/etc/polkit-1/localauthority/20-org.d` | Directorio escribible por todos |
| 22 | high | M3-PERM-002 | M3 | `/etc/polkit-1/localauthority/30-site.d` | Directorio escribible por todos |
| 23 | high | M3-PERM-002 | M3 | `/etc/polkit-1/localauthority/50-local.d` | Directorio escribible por todos |
| 24 | high | M3-PERM-002 | M3 | `/etc/polkit-1/localauthority/90-mandatory.d` | Directorio escribible por todos |
| 25 | high | M3-PERM-002 | M3 | `/etc/ppp/peers` | Directorio escribible por todos |
| 26 | high | M3-PERM-002 | M3 | `/etc/ppp/peers/provider` | Fichero escribible por todos |
| 27 | high | M3-PERM-002 | M3 | `/etc/ssl/private` | Directorio escribible por todos |
| 28 | high | M3-PERM-002 | M3 | `/mnt/mod/ctrl/RA_launch.sh` | Script o biblioteca escribible por todos |
| 29 | high | M3-PERM-002 | M3 | `/mnt/mod/ctrl/autocore.sh` | Script o biblioteca escribible por todos |
| 30 | high | M3-PERM-002 | M3 | `/mnt/mod/ctrl/bezels.sh` | Script o biblioteca escribible por todos |
| 31 | high | M3-PERM-002 | M3 | `/mnt/mod/ctrl/pwr_new.sh` | Script o biblioteca escribible por todos |
| 32 | high | M3-PERM-002 | M3 | `/mnt/mod/ctrl/random.sh` | Script o biblioteca escribible por todos |
| 33 | high | M3-PERM-002 | M3 | `/mnt/mod/ctrl/shaders.sh` | Script o biblioteca escribible por todos |
| 34 | high | M3-PERM-002 | M3 | `/mnt/mod/update/mod/graphic.py` | Script o biblioteca escribible por todos |
| 35 | high | M3-PERM-002 | M3 | `/mnt/mod/update/mod/input.py` | Script o biblioteca escribible por todos |
| 36 | high | M3-PERM-002 | M3 | `/mnt/mod/update/mod/language.py` | Script o biblioteca escribible por todos |
| 37 | high | M3-PERM-002 | M3 | `/mnt/mod/update/mod/main.py` | Script o biblioteca escribible por todos |
| 38 | high | M3-PERM-002 | M3 | `/mnt/mod/update/mod/update.py` | Script o biblioteca escribible por todos |
| 39 | high | M3-PERM-002 | M3 | `/mnt/mod/update/update.sh` | Script o biblioteca escribible por todos |
| 40 | high | M3-PERM-002 | M3 | `/root` | Directorio escribible por todos |
| 41 | high | M3-PERM-002 | M3 | `/root/.bash_history` | Fichero escribible por todos |
| 42 | high | M3-PERM-002 | M3 | `/root/.bashrc` | Fichero escribible por todos |
| 43 | high | M3-PERM-002 | M3 | `/root/.profile` | Fichero escribible por todos |
| 44 | high | M3-PERM-002 | M3 | `/root/.viminfo` | Fichero escribible por todos |
| 45 | high | M3-PERM-002 | M3 | `/usr/bin/evtest` | Fichero escribible por todos |
| 46 | high | M3-PERM-002 | M3 | `/usr/bin/mpv` | Fichero escribible por todos |
| 47 | high | M3-PERM-002 | M3 | `/usr/bin/unzip` | Fichero escribible por todos |
| 48 | high | M3-PERM-002 | M3 | `/usr/bin/zip` | Fichero escribible por todos |
| 49 | high | M3-PERM-002 | M3 | `/usr/lib/aarch64-linux-gnu/libjpeg.so.62` | Fichero escribible por todos |
| 50 | high | M3-PERM-002 | M3 | `/usr/lib/libass.so.9` | Fichero escribible por todos |
| 51 | high | M3-PERM-002 | M3 | `/usr/lib/libavcodec.so.58` | Fichero escribible por todos |
| 52 | high | M3-PERM-002 | M3 | `/usr/lib/libavdevice.so.58` | Fichero escribible por todos |
| 53 | high | M3-PERM-002 | M3 | `/usr/lib/libavfilter.so.7` | Fichero escribible por todos |
| 54 | high | M3-PERM-002 | M3 | `/usr/lib/libavformat.so.58` | Fichero escribible por todos |
| 55 | high | M3-PERM-002 | M3 | `/usr/lib/libavutil.so.56` | Fichero escribible por todos |
| 56 | high | M3-PERM-002 | M3 | `/usr/lib/libcrypto.so.1.1` | Fichero escribible por todos |
| 57 | high | M3-PERM-002 | M3 | `/usr/lib/libdav1d.so.6` | Fichero escribible por todos |
| 58 | high | M3-PERM-002 | M3 | `/usr/lib/libluajit-5.1.so.2` | Fichero escribible por todos |
| 59 | high | M3-PERM-002 | M3 | `/usr/lib/libspeex.so.1` | Fichero escribible por todos |
| 60 | high | M3-PERM-002 | M3 | `/usr/lib/libssl.so.1.1` | Fichero escribible por todos |
| 61 | high | M3-PERM-002 | M3 | `/usr/lib/libswresample.so.3` | Fichero escribible por todos |
| 62 | high | M3-PERM-002 | M3 | `/usr/lib/libswscale.so.5` | Fichero escribible por todos |
| 63 | high | M3-PERM-002 | M3 | `/usr/lib/modules` | Directorio escribible por todos |
| 64 | high | M3-PERM-002 | M3 | `/mnt/vendor/bin/video/FFplay.sh` | Script o biblioteca escribible por todos |
| 65 | high | M3-PERM-002 | M3 | `/mnt/vendor/ctrl/cpu_setting.sh` | Script o biblioteca escribible por todos |
| 66 | high | M3-PERM-002 | M3 | `/mnt/vendor/ctrl/forceOS.sh` | Script o biblioteca escribible por todos |
| 67 | high | M3-PERM-002 | M3 | `/mnt/vendor/ctrl/loadapp.sh` | Script o biblioteca escribible por todos |
| 68 | high | M3-PERM-002 | M3 | `/mnt/vendor/ctrl/mmc.sh` | Script o biblioteca escribible por todos |
| 69 | high | M3-PERM-002 | M3 | `/mnt/vendor/ctrl/mmc_new.sh` | Script o biblioteca escribible por todos |
| 70 | high | M3-PERM-002 | M3 | `/mnt/vendor/ctrl/moto.sh` | Script o biblioteca escribible por todos |
| 71 | high | M3-PERM-002 | M3 | `/mnt/vendor/ctrl/ntpd.sh` | Script o biblioteca escribible por todos |
| 72 | high | M3-PERM-002 | M3 | `/mnt/vendor/ctrl/pwr_new.sh` | Script o biblioteca escribible por todos |
| 73 | high | M3-PERM-002 | M3 | `/mnt/vendor/ctrl/setBluetooth.sh` | Script o biblioteca escribible por todos |
| 74 | high | M3-PERM-002 | M3 | `/mnt/vendor/ctrl/setMusic.sh` | Script o biblioteca escribible por todos |
| 75 | high | M3-PERM-002 | M3 | `/mnt/vendor/ctrl/setNDS.sh` | Script o biblioteca escribible por todos |
| 76 | high | M3-PERM-002 | M3 | `/mnt/vendor/ctrl/setPSP.sh` | Script o biblioteca escribible por todos |
| 77 | high | M3-PERM-002 | M3 | `/mnt/vendor/ctrl/setRA.sh` | Script o biblioteca escribible por todos |
| 78 | high | M3-PERM-002 | M3 | `/mnt/vendor/ctrl/udisk.sh` | Script o biblioteca escribible por todos |
| 79 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/drastic-modify/launch.sh` | Script o biblioteca escribible por todos |
| 80 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/emuJava/jdk/lib/libaudio.so` | Script o biblioteca escribible por todos |
| 81 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/emuJava/jdk/lib/libawt.so` | Script o biblioteca escribible por todos |
| 82 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/emuJava/jdk/lib/libawt_headless.so` | Script o biblioteca escribible por todos |
| 83 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/emuJava/jdk/lib/libdt_socket.so` | Script o biblioteca escribible por todos |
| 84 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/emuJava/jdk/lib/libextnet.so` | Script o biblioteca escribible por todos |
| 85 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/emuJava/jdk/lib/libfontmanager.so` | Script o biblioteca escribible por todos |
| 86 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/emuJava/jdk/lib/libfreetype.so` | Script o biblioteca escribible por todos |
| 87 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/emuJava/jdk/lib/libinstrument.so` | Script o biblioteca escribible por todos |
| 88 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/emuJava/jdk/lib/libj2gss.so` | Script o biblioteca escribible por todos |
| 89 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/emuJava/jdk/lib/libj2pcsc.so` | Script o biblioteca escribible por todos |
| 90 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/emuJava/jdk/lib/libj2pkcs11.so` | Script o biblioteca escribible por todos |
| 91 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/emuJava/jdk/lib/libjaas.so` | Script o biblioteca escribible por todos |
| 92 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/emuJava/jdk/lib/libjava.so` | Script o biblioteca escribible por todos |
| 93 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/emuJava/jdk/lib/libjavajpeg.so` | Script o biblioteca escribible por todos |
| 94 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/emuJava/jdk/lib/libjdwp.so` | Script o biblioteca escribible por todos |
| 95 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/emuJava/jdk/lib/libjimage.so` | Script o biblioteca escribible por todos |
| 96 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/emuJava/jdk/lib/libjli.so` | Script o biblioteca escribible por todos |
| 97 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/emuJava/jdk/lib/libjsig.so` | Script o biblioteca escribible por todos |
| 98 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/emuJava/jdk/lib/libjsound.so` | Script o biblioteca escribible por todos |
| 99 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/emuJava/jdk/lib/liblcms.so` | Script o biblioteca escribible por todos |
| 100 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/emuJava/jdk/lib/liblwjgl.so` | Script o biblioteca escribible por todos |
| 101 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/emuJava/jdk/lib/liblwjgl_opengles.so` | Script o biblioteca escribible por todos |
| 102 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/emuJava/jdk/lib/libm3g.so` | Script o biblioteca escribible por todos |
| 103 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/emuJava/jdk/lib/libmanagement.so` | Script o biblioteca escribible por todos |
| 104 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/emuJava/jdk/lib/libmanagement_agent.so` | Script o biblioteca escribible por todos |
| 105 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/emuJava/jdk/lib/libmanagement_ext.so` | Script o biblioteca escribible por todos |
| 106 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/emuJava/jdk/lib/libmicro3d.so` | Script o biblioteca escribible por todos |
| 107 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/emuJava/jdk/lib/libmlib_image.so` | Script o biblioteca escribible por todos |
| 108 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/emuJava/jdk/lib/libnet.so` | Script o biblioteca escribible por todos |
| 109 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/emuJava/jdk/lib/libnio.so` | Script o biblioteca escribible por todos |
| 110 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/emuJava/jdk/lib/libprefs.so` | Script o biblioteca escribible por todos |
| 111 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/emuJava/jdk/lib/librmi.so` | Script o biblioteca escribible por todos |
| 112 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/emuJava/jdk/lib/libsctp.so` | Script o biblioteca escribible por todos |
| 113 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/emuJava/jdk/lib/libsyslookup.so` | Script o biblioteca escribible por todos |
| 114 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/emuJava/jdk/lib/libverify.so` | Script o biblioteca escribible por todos |
| 115 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/emuJava/jdk/lib/libzip.so` | Script o biblioteca escribible por todos |
| 116 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/emuJava/jdk/lib/server/libjsig.so` | Script o biblioteca escribible por todos |
| 117 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/emuJava/jdk/lib/server/libjvm.so` | Script o biblioteca escribible por todos |
| 118 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/emuJava/launch.sh` | Script o biblioteca escribible por todos |
| 119 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/openBOR/scripts/openbor.sh` | Script o biblioteca escribible por todos |
| 120 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/retro/assets/xmb/NPMApng2PMApng.py` | Script o biblioteca escribible por todos |
| 121 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/retro/assets/xmb/convert.sh` | Script o biblioteca escribible por todos |
| 122 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/retro/cores/2048_libretro.so` | Script o biblioteca escribible por todos |
| 123 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/retro/cores/3dengine_libretro.so` | Script o biblioteca escribible por todos |
| 124 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/retro/cores/a5200_libretro.so` | Script o biblioteca escribible por todos |
| 125 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/retro/cores/atari800_libretro.so` | Script o biblioteca escribible por todos |
| 126 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/retro/cores/bluemsx_libretro.so` | Script o biblioteca escribible por todos |
| 127 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/retro/cores/cannonball_libretro.so` | Script o biblioteca escribible por todos |
| 128 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/retro/cores/dinothawr_libretro.so` | Script o biblioteca escribible por todos |
| 129 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/retro/cores/dosbox_pure_libretro.so` | Script o biblioteca escribible por todos |
| 130 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/retro/cores/easyrpg_libretro.so` | Script o biblioteca escribible por todos |
| 131 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/retro/cores/ecwolf_libretro.so` | Script o biblioteca escribible por todos |
| 132 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/retro/cores/fake08_libretro.so` | Script o biblioteca escribible por todos |
| 133 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/retro/cores/fbalpha2012_G_libretro.so` | Script o biblioteca escribible por todos |
| 134 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/retro/cores/fbalpha2012_cps1_libretro.so` | Script o biblioteca escribible por todos |
| 135 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/retro/cores/fbalpha2012_cps2_libretro.so` | Script o biblioteca escribible por todos |
| 136 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/retro/cores/fbalpha2012_cps3_libretro.so` | Script o biblioteca escribible por todos |
| 137 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/retro/cores/fbalpha2012_libretro.so` | Script o biblioteca escribible por todos |
| 138 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/retro/cores/fbalpha2012_neogeo_libretro.so` | Script o biblioteca escribible por todos |
| 139 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/retro/cores/fbalpha2016_libretro.so` | Script o biblioteca escribible por todos |
| 140 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/retro/cores/fbalpha2018_libretro.so` | Script o biblioteca escribible por todos |
| 141 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/retro/cores/fbalpha_libretro.so` | Script o biblioteca escribible por todos |
| 142 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/retro/cores/fbneo_G_libretro.so` | Script o biblioteca escribible por todos |
| 143 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/retro/cores/fbneo_libretro.so` | Script o biblioteca escribible por todos |
| 144 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/retro/cores/fceumm_libretro.so` | Script o biblioteca escribible por todos |
| 145 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/retro/cores/flycast_libretro.so` | Script o biblioteca escribible por todos |
| 146 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/retro/cores/flycast_xtreme_libretro.so` | Script o biblioteca escribible por todos |
| 147 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/retro/cores/gambatte_libretro.so` | Script o biblioteca escribible por todos |
| 148 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/retro/cores/gearboy_libretro.so` | Script o biblioteca escribible por todos |
| 149 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/retro/cores/genesis_plus_gx_libretro.so` | Script o biblioteca escribible por todos |
| 150 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/retro/cores/gpsp_libretro.so` | Script o biblioteca escribible por todos |
| 151 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/retro/cores/gw_libretro.so` | Script o biblioteca escribible por todos |
| 152 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/retro/cores/handy_libretro.so` | Script o biblioteca escribible por todos |
| 153 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/retro/cores/hatari_libretro.so` | Script o biblioteca escribible por todos |
| 154 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/retro/cores/mame2000_libretro.so` | Script o biblioteca escribible por todos |
| 155 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/retro/cores/mame2003_plus_G_libretro.so` | Script o biblioteca escribible por todos |
| 156 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/retro/cores/mame2003_plus_libretro.so` | Script o biblioteca escribible por todos |
| 157 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/retro/cores/mame2003_xtreme_libretro.so` | Script o biblioteca escribible por todos |
| 158 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/retro/cores/mame2010_libretro.so` | Script o biblioteca escribible por todos |
| 159 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/retro/cores/mame2022xtreme_libretro.so` | Script o biblioteca escribible por todos |
| 160 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/retro/cores/mednafen_ngp_libretro.so` | Script o biblioteca escribible por todos |
| 161 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/retro/cores/mednafen_pce_fast_libretro.so` | Script o biblioteca escribible por todos |
| 162 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/retro/cores/mednafen_vb_libretro.so` | Script o biblioteca escribible por todos |
| 163 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/retro/cores/mednafen_wswan_libretro.so` | Script o biblioteca escribible por todos |
| 164 | medium | M3-OTA-001 | M3 | `/mnt/mod/update/mod/update.py` | El actualizador deja ficheros escribibles por todos (777) |
| 165 | medium | M3-OTA-001 | M3 | `/mnt/mod/update/mod/update.py` | El actualizador desactiva las actualizaciones de seguridad |
| 166 | medium | M3-PERM-001 | M3 | `/usr/lib/openssh/ssh-keysign` | Binario setuid: ssh-keysign |
| 167 | medium | M3-PERM-001 | M3 | `/usr/lib/snapd/snap-confine` | Binario setuid: snap-confine |
| 168 | medium | M3-PERM-002 | M3 | `/emuelec` | Directorio escribible por todos |
| 169 | medium | M3-PERM-002 | M3 | `/emuelec/configs` | Directorio escribible por todos |
| 170 | medium | M3-PERM-002 | M3 | `/emuelec/configs/gptokeyb` | Directorio escribible por todos |
| 171 | medium | M3-PERM-002 | M3 | `/emuelec/configs/gptokeyb/default.gptk` | Fichero escribible por todos |
| 172 | medium | M3-PERM-002 | M3 | `/emuelec/configs/gptokeyb/solarus-run.gptk` | Fichero escribible por todos |
| 173 | medium | M3-PERM-002 | M3 | `/emuelec/saturn` | Directorio escribible por todos |
| 174 | medium | M3-PERM-002 | M3 | `/emuelec/saturn/input.cfg` | Fichero escribible por todos |
| 175 | medium | M3-PERM-002 | M3 | `/mnt` | Directorio escribible por todos |
| 176 | medium | M3-PERM-002 | M3 | `/mnt/mod/ctrl/apps` | Fichero escribible por todos |
| 177 | medium | M3-PERM-002 | M3 | `/mnt/mod/ctrl/autostart` | Fichero escribible por todos |
| 178 | medium | M3-PERM-002 | M3 | `/mnt/mod/ctrl/configs` | Directorio escribible por todos |
| 179 | medium | M3-PERM-002 | M3 | `/mnt/mod/ctrl/joy` | Fichero escribible por todos |
| 180 | medium | M3-PERM-002 | M3 | `/mnt/mod/ctrl/joyguid` | Fichero escribible por todos |
| 181 | medium | M3-PERM-002 | M3 | `/mnt/mod/ctrl/lastgame` | Fichero escribible por todos |
| 182 | medium | M3-PERM-002 | M3 | `/mnt/mod/ctrl/load` | Fichero escribible por todos |
| 183 | medium | M3-PERM-002 | M3 | `/mnt/mod/ctrl/ndscheat` | Fichero escribible por todos |
| 184 | medium | M3-PERM-002 | M3 | `/mnt/mod/ctrl/printstr` | Fichero escribible por todos |
| 185 | medium | M3-PERM-002 | M3 | `/mnt/mod/ctrl/res` | Directorio escribible por todos |
| 186 | medium | M3-PERM-002 | M3 | `/mnt/mod/ctrl/spy` | Fichero escribible por todos |
| 187 | medium | M3-PERM-002 | M3 | `/mnt/mod/ctrl/sw` | Fichero escribible por todos |
| 188 | medium | M3-PERM-002 | M3 | `/mnt/mod/ctrl/tips` | Fichero escribible por todos |
| 189 | medium | M3-PERM-002 | M3 | `/mnt/mod/ctrl/unzip` | Fichero escribible por todos |
| 190 | medium | M3-PERM-002 | M3 | `/mnt/mod/ctrl/volumeCtrl.dge` | Fichero escribible por todos |
| 191 | medium | M3-PERM-002 | M3 | `/mnt/mod/ctrl/zip` | Fichero escribible por todos |
| 192 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod` | Directorio escribible por todos |
| 193 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/__pycache__` | Directorio escribible por todos |
| 194 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/__pycache__/graphic.cpython-310.pyc` | Fichero escribible por todos |
| 195 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/__pycache__/input.cpython-310.pyc` | Fichero escribible por todos |
| 196 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/__pycache__/language.cpython-310.pyc` | Fichero escribible por todos |
| 197 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/__pycache__/main.cpython-310.pyc` | Fichero escribible por todos |
| 198 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/__pycache__/update.cpython-310.pyc` | Fichero escribible por todos |
| 199 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/data` | Directorio escribible por todos |
| 200 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/data/35.dep` | Fichero escribible por todos |
| 201 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/data/Roms.dep` | Fichero escribible por todos |
| 202 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/data/apps.dep` | Fichero escribible por todos |
| 203 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/data/hdmi.dep` | Fichero escribible por todos |
| 204 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/data/mnt.dep` | Fichero escribible por todos |
| 205 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/data/psp.dep` | Fichero escribible por todos |
| 206 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/data/shader.dep` | Fichero escribible por todos |
| 207 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/data/usr.dep` | Fichero escribible por todos |
| 208 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/lang` | Directorio escribible por todos |
| 209 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/lang/de_DE.json` | Fichero escribible por todos |
| 210 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/lang/en_US.json` | Fichero escribible por todos |
| 211 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/lang/es_LA.json` | Fichero escribible por todos |
| 212 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/lang/fr_FR.json` | Fichero escribible por todos |
| 213 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/lang/ja_JP.json` | Fichero escribible por todos |
| 214 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/lang/ko_KR.json` | Fichero escribible por todos |
| 215 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/lang/pt_BR.json` | Fichero escribible por todos |
| 216 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/lang/ru_RU.json` | Fichero escribible por todos |
| 217 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/lang/zh_CN.json` | Fichero escribible por todos |
| 218 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/lang/zh_TW.json` | Fichero escribible por todos |
| 219 | medium | M3-SVC-001 | M3 | `/etc/init.d/ssh` | Servicio remoto en el arranque: sshd |
| 220 | medium | M3-SVC-001 | M3 | `/etc/systemd/system/multi-user.target.wants/ssh.service` | Servicio remoto habilitado en systemd: ssh.service |
| 221 | low | M3-KEY-001 | M3 | `/usr/lib/python3/dist-packages/Cryptodome/SelfTest/Cipher/test_pkcs1_15.py` | Clave privada embebida (RSA PRIVATE KEY) |
| 222 | low | M3-KEY-001 | M3 | `/usr/lib/python3/dist-packages/Cryptodome/SelfTest/PublicKey/test_import_DSA.py` | Clave privada embebida (DSA PRIVATE KEY, ENCRYPTED PRIVATE KEY, PRIVATE KEY) |
| 223 | low | M3-KEY-001 | M3 | `/usr/lib/python3/dist-packages/Cryptodome/SelfTest/PublicKey/test_import_ECC.py` | Clave privada embebida (EC PRIVATE KEY) |
| 224 | low | M3-KEY-001 | M3 | `/usr/lib/python3/dist-packages/Cryptodome/SelfTest/PublicKey/test_import_RSA.py` | Clave privada embebida (ENCRYPTED PRIVATE KEY, PRIVATE KEY, RSA PRIVATE KEY) |
| 225 | low | M3-KEY-001 | M3 | `/usr/share/doc/libio-socket-ssl-perl/examples/simulate_proxy.pl` | Clave privada embebida (PRIVATE KEY) |
| 226 | low | M3-KEY-001 | M3 | `/usr/share/doc/libnet-ssleay-perl/examples/server_key.pem` | Clave privada embebida (RSA PRIVATE KEY) |
| 227 | low | M3-PERM-001 | M3 | `/usr/bin/fusermount3` | Binario setuid: fusermount3 |
| 228 | low | M3-PERM-001 | M3 | `/usr/bin/ssh-agent` | Binario setgid: ssh-agent |
| 229 | low | M3-PERM-001 | M3 | `/usr/bin/write.ul` | Binario setgid: write.ul |
| 230 | info | M3-PERM-002 | M3 | `/` | Más rutas escribibles por todos |
| 231 | info | M3-PERM-002 | M3 | `/` | Más rutas escribibles por todos |

### 1. [HIGH] Secreto en claro (psk)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/etc/NetworkManager/system-connections/***.nmconnection`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 15: psk = ******** (oculto en la versión pública)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 2. [HIGH] Secreto en claro (wpa_passphrase)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/etc/hostapd/hostapd.conf`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 17: wpa_passphrase = 12****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 3. [HIGH] Secreto en claro (secret)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/etc/ssl/openssl.cnf`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 351: secret = pa******** (10 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 4. [HIGH] Secreto en claro (secretag)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/retro/system/imame4all/catver.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 1621: secretag = Pl****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 5. [HIGH] Secreto en claro (secretag)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/retro/system/imame4all/catver.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 3863: secretag = .3**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 6. [HIGH] Secreto en claro (secretab)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/retro/system/mame2003/catver.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 3577: secretab = Un******** (13 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 7. [HIGH] Secreto en claro (secretag)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/retro/system/mame2003/catver.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 3578: secretag = Pl****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 8. [HIGH] Secreto en claro (secretab)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/retro/system/mame2010/cheat-origin-docs-and-credits.txt`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 4084: secretab = se******** (23 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 9. [HIGH] Clave privada embebida (OPENSSH PRIVATE KEY)

- **Regla:** M3-KEY-001 · **Módulo:** M3 · **CWE:** CWE-321
- **Ruta:** `/etc/ssh/ssh_host_ecdsa_key`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

La clave privada va dentro del firmware, así que es la misma en todas las unidades y cualquiera que descargue el firmware la tiene. Si es una clave de host SSH, todas las consolas comparten identidad y se puede suplantar a cualquiera de ellas (man-in-the-middle).

**Evidencia:**

```text
-----BEGIN OPENSSH PRIVATE KEY-----
```

**Recomendación:** Eliminar la clave del firmware y generar claves únicas en el primer arranque.

### 10. [HIGH] Clave privada embebida (OPENSSH PRIVATE KEY)

- **Regla:** M3-KEY-001 · **Módulo:** M3 · **CWE:** CWE-321
- **Ruta:** `/etc/ssh/ssh_host_ed25519_key`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

La clave privada va dentro del firmware, así que es la misma en todas las unidades y cualquiera que descargue el firmware la tiene. Si es una clave de host SSH, todas las consolas comparten identidad y se puede suplantar a cualquiera de ellas (man-in-the-middle).

**Evidencia:**

```text
-----BEGIN OPENSSH PRIVATE KEY-----
```

**Recomendación:** Eliminar la clave del firmware y generar claves únicas en el primer arranque.

### 11. [HIGH] Clave privada embebida (OPENSSH PRIVATE KEY)

- **Regla:** M3-KEY-001 · **Módulo:** M3 · **CWE:** CWE-321
- **Ruta:** `/etc/ssh/ssh_host_rsa_key`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

La clave privada va dentro del firmware, así que es la misma en todas las unidades y cualquiera que descargue el firmware la tiene. Si es una clave de host SSH, todas las consolas comparten identidad y se puede suplantar a cualquiera de ellas (man-in-the-middle).

**Evidencia:**

```text
-----BEGIN OPENSSH PRIVATE KEY-----
```

**Recomendación:** Eliminar la clave del firmware y generar claves únicas en el primer arranque.

### 12. [HIGH] Clave privada embebida (DSA PRIVATE KEY, EC PRIVATE KEY, PRIVATE KEY, RSA PRIVATE KEY)

- **Regla:** M3-KEY-001 · **Módulo:** M3 · **CWE:** CWE-321
- **Ruta:** `/usr/lib/aarch64-linux-gnu/libgnutls.so.30.31.0`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

La clave privada va dentro del firmware, así que es la misma en todas las unidades y cualquiera que descargue el firmware la tiene.

**Evidencia:**

```text
-----BEGIN DSA PRIVATE KEY----- / -----BEGIN EC PRIVATE KEY----- / -----BEGIN PRIVATE KEY----- / -----BEGIN RSA PRIVATE KEY-----
```

**Recomendación:** Eliminar la clave del firmware y generar claves únicas en el primer arranque.

### 13. [HIGH] Actualización instalada sin verificar la firma

- **Regla:** M3-OTA-001 · **Módulo:** M3 · **CWE:** CWE-494, CWE-319, CWE-295
- **Ruta:** `/mnt/mod/update/mod/main.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

El script escribe el firmware o el sistema y no verifica ninguna firma. Quien pueda colocar un paquete (tarjeta SD, descarga) consigue ejecutar código como root.

**Evidencia:**

```text
línea 49: zip_ref.extractall("/")
```

**Recomendación:** Firmar los paquetes de actualización y verificar la firma en el dispositivo antes de instalar (p. ej. swupdate con -k, RAUC o openssl dgst -verify).

### 14. [HIGH] Actualización instalada sin verificar la firma

- **Regla:** M3-OTA-001 · **Módulo:** M3 · **CWE:** CWE-494, CWE-319, CWE-295
- **Ruta:** `/mnt/mod/update/mod/update.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

El script escribe el firmware o el sistema y no verifica ninguna firma. Quien pueda colocar un paquete (tarjeta SD, descarga) consigue ejecutar código como root.

**Evidencia:**

```text
línea 400: ("mnt.dep", "/"),
```

**Recomendación:** Firmar los paquetes de actualización y verificar la firma en el dispositivo antes de instalar (p. ej. swupdate con -k, RAUC o openssl dgst -verify).

### 15. [HIGH] Directorio escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/etc/chatscripts`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
drwxrwsrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 16. [HIGH] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/etc/chatscripts/gprs`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 17. [HIGH] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/etc/chatscripts/pap`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 18. [HIGH] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/etc/chatscripts/provider`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 19. [HIGH] Directorio escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/etc/polkit-1/localauthority`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
drwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 20. [HIGH] Directorio escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/etc/polkit-1/localauthority/10-vendor.d`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
drwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 21. [HIGH] Directorio escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/etc/polkit-1/localauthority/20-org.d`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
drwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 22. [HIGH] Directorio escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/etc/polkit-1/localauthority/30-site.d`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
drwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 23. [HIGH] Directorio escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/etc/polkit-1/localauthority/50-local.d`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
drwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 24. [HIGH] Directorio escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/etc/polkit-1/localauthority/90-mandatory.d`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
drwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 25. [HIGH] Directorio escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/etc/ppp/peers`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
drwxrwsrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 26. [HIGH] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/etc/ppp/peers/provider`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 27. [HIGH] Directorio escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/etc/ssl/private`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
drwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 28. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/ctrl/RA_launch.sh`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 29. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/ctrl/autocore.sh`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 30. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/ctrl/bezels.sh`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 31. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/ctrl/pwr_new.sh`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 32. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/ctrl/random.sh`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 33. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/ctrl/shaders.sh`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 34. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/graphic.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 35. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/input.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 36. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/language.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 37. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/main.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 38. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/update.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 39. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/update.sh`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 40. [HIGH] Directorio escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/root`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
drwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 41. [HIGH] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/root/.bash_history`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 42. [HIGH] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/root/.bashrc`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 43. [HIGH] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/root/.profile`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 44. [HIGH] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/root/.viminfo`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 45. [HIGH] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/usr/bin/evtest`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 46. [HIGH] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/usr/bin/mpv`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 47. [HIGH] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/usr/bin/unzip`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 48. [HIGH] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/usr/bin/zip`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 49. [HIGH] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/usr/lib/aarch64-linux-gnu/libjpeg.so.62`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 50. [HIGH] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/usr/lib/libass.so.9`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 51. [HIGH] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/usr/lib/libavcodec.so.58`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 52. [HIGH] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/usr/lib/libavdevice.so.58`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 53. [HIGH] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/usr/lib/libavfilter.so.7`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 54. [HIGH] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/usr/lib/libavformat.so.58`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 55. [HIGH] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/usr/lib/libavutil.so.56`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 56. [HIGH] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/usr/lib/libcrypto.so.1.1`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 57. [HIGH] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/usr/lib/libdav1d.so.6`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 58. [HIGH] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/usr/lib/libluajit-5.1.so.2`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 59. [HIGH] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/usr/lib/libspeex.so.1`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 60. [HIGH] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/usr/lib/libssl.so.1.1`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 61. [HIGH] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/usr/lib/libswresample.so.3`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 62. [HIGH] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/usr/lib/libswscale.so.5`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 63. [HIGH] Directorio escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/usr/lib/modules`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
drwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 64. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/bin/video/FFplay.sh`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 65. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/ctrl/cpu_setting.sh`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 66. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/ctrl/forceOS.sh`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 67. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/ctrl/loadapp.sh`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 68. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/ctrl/mmc.sh`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 69. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/ctrl/mmc_new.sh`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 70. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/ctrl/moto.sh`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 71. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/ctrl/ntpd.sh`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 72. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/ctrl/pwr_new.sh`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 73. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/ctrl/setBluetooth.sh`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 74. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/ctrl/setMusic.sh`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 75. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/ctrl/setNDS.sh`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 76. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/ctrl/setPSP.sh`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 77. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/ctrl/setRA.sh`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 78. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/ctrl/udisk.sh`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 79. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/drastic-modify/launch.sh`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=65534 gid=65534
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 80. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/emuJava/jdk/lib/libaudio.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=65534
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 81. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/emuJava/jdk/lib/libawt.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=65534
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 82. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/emuJava/jdk/lib/libawt_headless.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=65534
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 83. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/emuJava/jdk/lib/libdt_socket.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=65534
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 84. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/emuJava/jdk/lib/libextnet.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=65534
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 85. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/emuJava/jdk/lib/libfontmanager.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=65534
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 86. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/emuJava/jdk/lib/libfreetype.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=65534
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 87. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/emuJava/jdk/lib/libinstrument.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=65534
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 88. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/emuJava/jdk/lib/libj2gss.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=65534
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 89. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/emuJava/jdk/lib/libj2pcsc.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=65534
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 90. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/emuJava/jdk/lib/libj2pkcs11.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=65534
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 91. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/emuJava/jdk/lib/libjaas.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=65534
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 92. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/emuJava/jdk/lib/libjava.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=65534
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 93. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/emuJava/jdk/lib/libjavajpeg.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=65534
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 94. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/emuJava/jdk/lib/libjdwp.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=65534
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 95. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/emuJava/jdk/lib/libjimage.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=65534
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 96. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/emuJava/jdk/lib/libjli.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=65534
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 97. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/emuJava/jdk/lib/libjsig.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=65534
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 98. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/emuJava/jdk/lib/libjsound.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=65534
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 99. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/emuJava/jdk/lib/liblcms.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=65534
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 100. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/emuJava/jdk/lib/liblwjgl.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=65534
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 101. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/emuJava/jdk/lib/liblwjgl_opengles.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=65534
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 102. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/emuJava/jdk/lib/libm3g.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=65534
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 103. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/emuJava/jdk/lib/libmanagement.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=65534
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 104. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/emuJava/jdk/lib/libmanagement_agent.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=65534
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 105. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/emuJava/jdk/lib/libmanagement_ext.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=65534
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 106. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/emuJava/jdk/lib/libmicro3d.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=65534
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 107. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/emuJava/jdk/lib/libmlib_image.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=65534
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 108. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/emuJava/jdk/lib/libnet.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=65534
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 109. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/emuJava/jdk/lib/libnio.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=65534
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 110. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/emuJava/jdk/lib/libprefs.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=65534
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 111. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/emuJava/jdk/lib/librmi.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=65534
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 112. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/emuJava/jdk/lib/libsctp.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=65534
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 113. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/emuJava/jdk/lib/libsyslookup.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=65534
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 114. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/emuJava/jdk/lib/libverify.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=65534
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 115. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/emuJava/jdk/lib/libzip.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=65534
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 116. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/emuJava/jdk/lib/server/libjsig.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=65534
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 117. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/emuJava/jdk/lib/server/libjvm.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=65534
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 118. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/emuJava/launch.sh`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=65534 gid=65534
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 119. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/openBOR/scripts/openbor.sh`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 120. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/retro/assets/xmb/NPMApng2PMApng.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 121. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/retro/assets/xmb/convert.sh`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 122. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/retro/cores/2048_libretro.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 123. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/retro/cores/3dengine_libretro.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 124. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/retro/cores/a5200_libretro.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 125. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/retro/cores/atari800_libretro.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 126. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/retro/cores/bluemsx_libretro.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 127. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/retro/cores/cannonball_libretro.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 128. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/retro/cores/dinothawr_libretro.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 129. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/retro/cores/dosbox_pure_libretro.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 130. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/retro/cores/easyrpg_libretro.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 131. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/retro/cores/ecwolf_libretro.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 132. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/retro/cores/fake08_libretro.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 133. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/retro/cores/fbalpha2012_G_libretro.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 134. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/retro/cores/fbalpha2012_cps1_libretro.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 135. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/retro/cores/fbalpha2012_cps2_libretro.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 136. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/retro/cores/fbalpha2012_cps3_libretro.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 137. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/retro/cores/fbalpha2012_libretro.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 138. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/retro/cores/fbalpha2012_neogeo_libretro.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 139. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/retro/cores/fbalpha2016_libretro.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 140. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/retro/cores/fbalpha2018_libretro.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 141. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/retro/cores/fbalpha_libretro.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 142. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/retro/cores/fbneo_G_libretro.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 143. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/retro/cores/fbneo_libretro.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 144. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/retro/cores/fceumm_libretro.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 145. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/retro/cores/flycast_libretro.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 146. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/retro/cores/flycast_xtreme_libretro.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 147. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/retro/cores/gambatte_libretro.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 148. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/retro/cores/gearboy_libretro.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 149. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/retro/cores/genesis_plus_gx_libretro.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 150. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/retro/cores/gpsp_libretro.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 151. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/retro/cores/gw_libretro.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 152. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/retro/cores/handy_libretro.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 153. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/retro/cores/hatari_libretro.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 154. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/retro/cores/mame2000_libretro.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 155. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/retro/cores/mame2003_plus_G_libretro.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 156. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/retro/cores/mame2003_plus_libretro.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 157. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/retro/cores/mame2003_xtreme_libretro.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 158. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/retro/cores/mame2010_libretro.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 159. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/retro/cores/mame2022xtreme_libretro.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 160. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/retro/cores/mednafen_ngp_libretro.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 161. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/retro/cores/mednafen_pce_fast_libretro.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 162. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/retro/cores/mednafen_vb_libretro.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 163. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/retro/cores/mednafen_wswan_libretro.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 164. [MEDIUM] El actualizador deja ficheros escribibles por todos (777)

- **Regla:** M3-OTA-001 · **Módulo:** M3 · **CWE:** CWE-494, CWE-319, CWE-295
- **Ruta:** `/mnt/mod/update/mod/update.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

El proceso de actualización aplica permisos 777: cualquier usuario puede modificar después lo instalado, y si son scripts o binarios que ejecuta root, escalar privilegios.

**Evidencia:**

```text
línea 293: full_path.chmod(0o777) (y 4 más)
```

**Recomendación:** Instalar con permisos mínimos (0755 para ejecutables, 0644 para el resto).

### 165. [MEDIUM] El actualizador desactiva las actualizaciones de seguridad

- **Regla:** M3-OTA-001 · **Módulo:** M3 · **CWE:** CWE-494, CWE-319, CWE-295
- **Ruta:** `/mnt/mod/update/mod/update.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

Desinstala o desactiva unattended-upgrades: el sistema deja de recibir los parches de seguridad de la distribución.

**Evidencia:**

```text
línea 445: futures.append(executor.submit(subprocess.run, ["apt", "-y", "remove", "unattended-upgrades"],
```

**Recomendación:** No desactivar las actualizaciones de seguridad o proporcionarlas por otra vía.

### 166. [MEDIUM] Binario setuid: ssh-keysign

- **Regla:** M3-PERM-001 · **Módulo:** M3 · **CWE:** CWE-250
- **Ruta:** `/usr/lib/openssh/ssh-keysign`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

ssh-keysign se ejecuta con los privilegios de su propietario (setuid).

**Evidencia:**

```text
-rwsr-xr-x uid=0 gid=0
```

**Recomendación:** Quitar el bit (chmod u-s / g-s) salvo que sea imprescindible; en BusyBox, usar FEATURE_SUID con busybox.conf o binarios separados.

### 167. [MEDIUM] Binario setuid: snap-confine

- **Regla:** M3-PERM-001 · **Módulo:** M3 · **CWE:** CWE-250
- **Ruta:** `/usr/lib/snapd/snap-confine`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

snap-confine se ejecuta con los privilegios de su propietario (setuid).

**Evidencia:**

```text
-rwsr-xr-x uid=0 gid=0
```

**Recomendación:** Quitar el bit (chmod u-s / g-s) salvo que sea imprescindible; en BusyBox, usar FEATURE_SUID con busybox.conf o binarios separados.

### 168. [MEDIUM] Directorio escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/emuelec`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
drwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 169. [MEDIUM] Directorio escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/emuelec/configs`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
drwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 170. [MEDIUM] Directorio escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/emuelec/configs/gptokeyb`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
drwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 171. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/emuelec/configs/gptokeyb/default.gptk`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 172. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/emuelec/configs/gptokeyb/solarus-run.gptk`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 173. [MEDIUM] Directorio escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/emuelec/saturn`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
drwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 174. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/emuelec/saturn/input.cfg`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=65534 gid=65534
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 175. [MEDIUM] Directorio escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
drwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 176. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/ctrl/apps`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 177. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/ctrl/autostart`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 178. [MEDIUM] Directorio escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/ctrl/configs`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
drwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 179. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/ctrl/joy`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 180. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/ctrl/joyguid`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 181. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/ctrl/lastgame`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 182. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/ctrl/load`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 183. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/ctrl/ndscheat`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 184. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/ctrl/printstr`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 185. [MEDIUM] Directorio escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/ctrl/res`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
drwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 186. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/ctrl/spy`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 187. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/ctrl/sw`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 188. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/ctrl/tips`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 189. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/ctrl/unzip`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 190. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/ctrl/volumeCtrl.dge`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 191. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/ctrl/zip`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 192. [MEDIUM] Directorio escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
drwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 193. [MEDIUM] Directorio escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/__pycache__`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
drwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 194. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/__pycache__/graphic.cpython-310.pyc`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 195. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/__pycache__/input.cpython-310.pyc`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 196. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/__pycache__/language.cpython-310.pyc`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 197. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/__pycache__/main.cpython-310.pyc`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 198. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/__pycache__/update.cpython-310.pyc`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 199. [MEDIUM] Directorio escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/data`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
drwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 200. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/data/35.dep`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 201. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/data/Roms.dep`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 202. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/data/apps.dep`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 203. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/data/hdmi.dep`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 204. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/data/mnt.dep`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 205. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/data/psp.dep`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 206. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/data/shader.dep`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 207. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/data/usr.dep`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 208. [MEDIUM] Directorio escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/lang`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
drwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 209. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/lang/de_DE.json`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 210. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/lang/en_US.json`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 211. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/lang/es_LA.json`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 212. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/lang/fr_FR.json`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 213. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/lang/ja_JP.json`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 214. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/lang/ko_KR.json`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 215. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/lang/pt_BR.json`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 216. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/lang/ru_RU.json`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 217. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/lang/zh_CN.json`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 218. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/lang/zh_TW.json`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 219. [MEDIUM] Servicio remoto en el arranque: sshd

- **Regla:** M3-SVC-001 · **Módulo:** M3 · **CWE:** CWE-1188, CWE-319
- **Ruta:** `/etc/init.d/ssh`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

Servidor SSH expuesto: el riesgo depende de las credenciales y claves de host.

**Evidencia:**

```text
línea 16: test -x /usr/sbin/sshd || exit 0
```

**Recomendación:** Desactivar el servicio por defecto o dejar que el usuario lo active, con credenciales propias de cada dispositivo.

### 220. [MEDIUM] Servicio remoto habilitado en systemd: ssh.service

- **Regla:** M3-SVC-001 · **Módulo:** M3 · **CWE:** CWE-1188, CWE-319
- **Ruta:** `/etc/systemd/system/multi-user.target.wants/ssh.service`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

Servidor SSH expuesto: el riesgo depende de las credenciales y claves de host.

**Evidencia:**

```text
/etc/systemd/system/multi-user.target.wants/ssh.service -> /lib/systemd/system/ssh.service
```

**Recomendación:** Deshabilitar la unidad (systemctl disable) en la imagen de fábrica.

### 221. [LOW] Clave privada embebida (RSA PRIVATE KEY)

- **Regla:** M3-KEY-001 · **Módulo:** M3 · **CWE:** CWE-321
- **Ruta:** `/usr/lib/python3/dist-packages/Cryptodome/SelfTest/Cipher/test_pkcs1_15.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

La clave privada va dentro del firmware, así que es la misma en todas las unidades y cualquiera que descargue el firmware la tiene. La ruta sugiere que es una clave de ejemplo o de tests.

**Evidencia:**

```text
-----BEGIN RSA PRIVATE KEY-----
```

**Recomendación:** Eliminar la clave del firmware y generar claves únicas en el primer arranque.

### 222. [LOW] Clave privada embebida (DSA PRIVATE KEY, ENCRYPTED PRIVATE KEY, PRIVATE KEY)

- **Regla:** M3-KEY-001 · **Módulo:** M3 · **CWE:** CWE-321
- **Ruta:** `/usr/lib/python3/dist-packages/Cryptodome/SelfTest/PublicKey/test_import_DSA.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

La clave privada va dentro del firmware, así que es la misma en todas las unidades y cualquiera que descargue el firmware la tiene. La clave está cifrada; el riesgo depende de la robustez de la contraseña. La ruta sugiere que es una clave de ejemplo o de tests.

**Evidencia:**

```text
-----BEGIN DSA PRIVATE KEY----- / -----BEGIN ENCRYPTED PRIVATE KEY----- / -----BEGIN PRIVATE KEY-----
```

**Recomendación:** Eliminar la clave del firmware y generar claves únicas en el primer arranque.

### 223. [LOW] Clave privada embebida (EC PRIVATE KEY)

- **Regla:** M3-KEY-001 · **Módulo:** M3 · **CWE:** CWE-321
- **Ruta:** `/usr/lib/python3/dist-packages/Cryptodome/SelfTest/PublicKey/test_import_ECC.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

La clave privada va dentro del firmware, así que es la misma en todas las unidades y cualquiera que descargue el firmware la tiene. La ruta sugiere que es una clave de ejemplo o de tests.

**Evidencia:**

```text
-----BEGIN EC PRIVATE KEY-----
```

**Recomendación:** Eliminar la clave del firmware y generar claves únicas en el primer arranque.

### 224. [LOW] Clave privada embebida (ENCRYPTED PRIVATE KEY, PRIVATE KEY, RSA PRIVATE KEY)

- **Regla:** M3-KEY-001 · **Módulo:** M3 · **CWE:** CWE-321
- **Ruta:** `/usr/lib/python3/dist-packages/Cryptodome/SelfTest/PublicKey/test_import_RSA.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

La clave privada va dentro del firmware, así que es la misma en todas las unidades y cualquiera que descargue el firmware la tiene. La clave está cifrada; el riesgo depende de la robustez de la contraseña. La ruta sugiere que es una clave de ejemplo o de tests.

**Evidencia:**

```text
-----BEGIN ENCRYPTED PRIVATE KEY----- / -----BEGIN PRIVATE KEY----- / -----BEGIN RSA PRIVATE KEY-----
```

**Recomendación:** Eliminar la clave del firmware y generar claves únicas en el primer arranque.

### 225. [LOW] Clave privada embebida (PRIVATE KEY)

- **Regla:** M3-KEY-001 · **Módulo:** M3 · **CWE:** CWE-321
- **Ruta:** `/usr/share/doc/libio-socket-ssl-perl/examples/simulate_proxy.pl`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

La clave privada va dentro del firmware, así que es la misma en todas las unidades y cualquiera que descargue el firmware la tiene. La ruta sugiere que es una clave de ejemplo o de tests.

**Evidencia:**

```text
-----BEGIN PRIVATE KEY-----
```

**Recomendación:** Eliminar la clave del firmware y generar claves únicas en el primer arranque.

### 226. [LOW] Clave privada embebida (RSA PRIVATE KEY)

- **Regla:** M3-KEY-001 · **Módulo:** M3 · **CWE:** CWE-321
- **Ruta:** `/usr/share/doc/libnet-ssleay-perl/examples/server_key.pem`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

La clave privada va dentro del firmware, así que es la misma en todas las unidades y cualquiera que descargue el firmware la tiene. La clave está cifrada; el riesgo depende de la robustez de la contraseña. La ruta sugiere que es una clave de ejemplo o de tests.

**Evidencia:**

```text
-----BEGIN RSA PRIVATE KEY-----
```

**Recomendación:** Eliminar la clave del firmware y generar claves únicas en el primer arranque.

### 227. [LOW] Binario setuid: fusermount3

- **Regla:** M3-PERM-001 · **Módulo:** M3 · **CWE:** CWE-250
- **Ruta:** `/usr/bin/fusermount3`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

fusermount3 se ejecuta con los privilegios de su propietario (setuid).

**Evidencia:**

```text
-rwsr-xr-x uid=0 gid=0
```

**Recomendación:** Quitar el bit (chmod u-s / g-s) salvo que sea imprescindible; en BusyBox, usar FEATURE_SUID con busybox.conf o binarios separados.

### 228. [LOW] Binario setgid: ssh-agent

- **Regla:** M3-PERM-001 · **Módulo:** M3 · **CWE:** CWE-250
- **Ruta:** `/usr/bin/ssh-agent`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

ssh-agent se ejecuta con los privilegios de su propietario (setgid).

**Evidencia:**

```text
-rwxr-sr-x uid=0 gid=112
```

**Recomendación:** Quitar el bit (chmod u-s / g-s) salvo que sea imprescindible; en BusyBox, usar FEATURE_SUID con busybox.conf o binarios separados.

### 229. [LOW] Binario setgid: write.ul

- **Regla:** M3-PERM-001 · **Módulo:** M3 · **CWE:** CWE-250
- **Ruta:** `/usr/bin/write.ul`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

write.ul se ejecuta con los privilegios de su propietario (setgid).

**Evidencia:**

```text
-rwxr-sr-x uid=0 gid=0
```

**Recomendación:** Quitar el bit (chmod u-s / g-s) salvo que sea imprescindible; en BusyBox, usar FEATURE_SUID con busybox.conf o binarios separados.

### 230. [INFO] Más rutas escribibles por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p5-rootfs`

**Evidencia:**

```text
179 rutas más no se muestran (límite 100); ver metadata-N.json
```

### 231. [INFO] Más rutas escribibles por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-27-0053-rg35xx-plus-rixelhk/extracted/p6-appfs`

**Evidencia:**

```text
32901 rutas más no se muestran (límite 100); ver metadata-N.json
```
