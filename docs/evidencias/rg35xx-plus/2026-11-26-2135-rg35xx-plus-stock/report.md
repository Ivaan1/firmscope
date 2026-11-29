# Informe FirmScope

Generado: 2026-11-26T20:55:48+00:00 · FirmScope 0.1.0

## Entrada

| Campo | Valor |
|---|---|
| path | `/mnt/d/fw/rg35xx_sd.img` |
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

- Comando: `/usr/sbin/debugfs -c -R rdump / . /mnt/d/fw/rg35xx_sd.img?offset=2302672896`
- Comando: `/usr/sbin/debugfs -c -R rdump / . /mnt/d/fw/rg35xx_sd.img?offset=9818865664`
- Comando: `/usr/sbin/debugfs -c -R rdump / . /mnt/d/fw/rg35xx_sd.img?offset=14113832960`

## Rootfs analizados

- `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`
  - Metadatos leídos con debugfs de `/mnt/d/fw/rg35xx_sd.img (offset 0x89400000)`
  - 93315 entradas, 14623 enlaces simbólicos
- `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`
  - Partición auxiliar, analizada como montada en `/mnt/vendor`
  - Metadatos leídos con debugfs de `/mnt/d/fw/rg35xx_sd.img (offset 0x249400000)`
  - 35003 entradas, 33 enlaces simbólicos
- `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p7-UDISK`
  - Partición auxiliar, analizada como montada en `/particion-p7-UDISK`
  - Metadatos leídos con debugfs de `/mnt/d/fw/rg35xx_sd.img (offset 0x349400000)`
  - 7 entradas, 0 enlaces simbólicos

## Resumen

| Severidad | Hallazgos |
|---|---|
| critical | 0 |
| high | 407 |
| medium | 57 |
| low | 9 |
| info | 2 |
| **total** | **475** |

## Hallazgos

| # | Severidad | Regla | Módulo | Ruta | Título |
|---|---|---|---|---|---|
| 1 | high | M3-CRED-002 | M3 | `/etc/hostapd/hostapd.conf` | Secreto en claro (wpa_passphrase) |
| 2 | high | M3-CRED-002 | M3 | `/etc/ssl/openssl.cnf` | Secreto en claro (secret) |
| 3 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/assets/lang/ar_AE.ini` | Secreto en claro (password.) |
| 4 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/assets/lang/ar_AE.ini` | Secreto en claro (Password) |
| 5 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/assets/lang/az_AZ.ini` | Secreto en claro (password.) |
| 6 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/assets/lang/az_AZ.ini` | Secreto en claro (Password) |
| 7 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/assets/lang/be_BY.ini` | Secreto en claro (password.) |
| 8 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/assets/lang/be_BY.ini` | Secreto en claro (Password) |
| 9 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/assets/lang/bg_BG.ini` | Secreto en claro (password.) |
| 10 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/assets/lang/bg_BG.ini` | Secreto en claro (Password) |
| 11 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/assets/lang/ca_ES.ini` | Secreto en claro (password.) |
| 12 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/assets/lang/ca_ES.ini` | Secreto en claro (Password) |
| 13 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/assets/lang/cz_CZ.ini` | Secreto en claro (password.) |
| 14 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/assets/lang/cz_CZ.ini` | Secreto en claro (Password) |
| 15 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/assets/lang/da_DK.ini` | Secreto en claro (password.) |
| 16 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/assets/lang/da_DK.ini` | Secreto en claro (Password) |
| 17 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/assets/lang/de_DE.ini` | Secreto en claro (password.) |
| 18 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/assets/lang/de_DE.ini` | Secreto en claro (Password) |
| 19 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/assets/lang/dr_ID.ini` | Secreto en claro (password.) |
| 20 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/assets/lang/dr_ID.ini` | Secreto en claro (Password) |
| 21 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/assets/lang/en_US.ini` | Secreto en claro (password.) |
| 22 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/assets/lang/en_US.ini` | Secreto en claro (Password) |
| 23 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/assets/lang/es_ES.ini` | Secreto en claro (Password) |
| 24 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/assets/lang/es_LA.ini` | Secreto en claro (Password) |
| 25 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/assets/lang/fa_IR.ini` | Secreto en claro (password.) |
| 26 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/assets/lang/fi_FI.ini` | Secreto en claro (password.) |
| 27 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/assets/lang/fi_FI.ini` | Secreto en claro (Password) |
| 28 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/assets/lang/fr_FR.ini` | Secreto en claro (password.) |
| 29 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/assets/lang/fr_FR.ini` | Secreto en claro (Password) |
| 30 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/assets/lang/gl_ES.ini` | Secreto en claro (password.) |
| 31 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/assets/lang/gl_ES.ini` | Secreto en claro (Password) |
| 32 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/assets/lang/gr_EL.ini` | Secreto en claro (password.) |
| 33 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/assets/lang/gr_EL.ini` | Secreto en claro (Password) |
| 34 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/assets/lang/he_IL.ini` | Secreto en claro (password.) |
| 35 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/assets/lang/he_IL.ini` | Secreto en claro (Password) |
| 36 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/assets/lang/he_IL_invert.ini` | Secreto en claro (password.) |
| 37 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/assets/lang/he_IL_invert.ini` | Secreto en claro (Password) |
| 38 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/assets/lang/hr_HR.ini` | Secreto en claro (password.) |
| 39 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/assets/lang/hr_HR.ini` | Secreto en claro (Password) |
| 40 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/assets/lang/hu_HU.ini` | Secreto en claro (Password) |
| 41 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/assets/lang/id_ID.ini` | Secreto en claro (password.) |
| 42 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/assets/lang/id_ID.ini` | Secreto en claro (Password) |
| 43 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/assets/lang/it_IT.ini` | Secreto en claro (password.) |
| 44 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/assets/lang/it_IT.ini` | Secreto en claro (Password) |
| 45 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/assets/lang/ja_JP.ini` | Secreto en claro (password.) |
| 46 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/assets/lang/ja_JP.ini` | Secreto en claro (Password) |
| 47 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/assets/lang/jv_ID.ini` | Secreto en claro (password.) |
| 48 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/assets/lang/jv_ID.ini` | Secreto en claro (Password) |
| 49 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/assets/lang/ko_KR.ini` | Secreto en claro (password.) |
| 50 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/assets/lang/ko_KR.ini` | Secreto en claro (Password) |
| 51 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/assets/lang/ku_SO.ini` | Secreto en claro (password.) |
| 52 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/assets/lang/ku_SO.ini` | Secreto en claro (Password) |
| 53 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/assets/lang/lo_LA.ini` | Secreto en claro (password.) |
| 54 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/assets/lang/lo_LA.ini` | Secreto en claro (Password) |
| 55 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/assets/lang/lt-LT.ini` | Secreto en claro (password.) |
| 56 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/assets/lang/lt-LT.ini` | Secreto en claro (Password) |
| 57 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/assets/lang/ms_MY.ini` | Secreto en claro (password.) |
| 58 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/assets/lang/ms_MY.ini` | Secreto en claro (Password) |
| 59 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/assets/lang/nl_NL.ini` | Secreto en claro (password.) |
| 60 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/assets/lang/nl_NL.ini` | Secreto en claro (Password) |
| 61 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/assets/lang/no_NO.ini` | Secreto en claro (password.) |
| 62 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/assets/lang/no_NO.ini` | Secreto en claro (Password) |
| 63 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/assets/lang/pl_PL.ini` | Secreto en claro (password.) |
| 64 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/assets/lang/pl_PL.ini` | Secreto en claro (Password) |
| 65 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/assets/lang/pt_BR.ini` | Secreto en claro (password.) |
| 66 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/assets/lang/pt_BR.ini` | Secreto en claro (Password) |
| 67 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/assets/lang/pt_PT.ini` | Secreto en claro (Password) |
| 68 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/assets/lang/ro_RO.ini` | Secreto en claro (password.) |
| 69 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/assets/lang/ro_RO.ini` | Secreto en claro (Password) |
| 70 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/assets/lang/ru_RU.ini` | Secreto en claro (Password) |
| 71 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/assets/lang/sv_SE.ini` | Secreto en claro (password.) |
| 72 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/assets/lang/sv_SE.ini` | Secreto en claro (Password) |
| 73 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/assets/lang/tg_PH.ini` | Secreto en claro (password.) |
| 74 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/assets/lang/tg_PH.ini` | Secreto en claro (Password) |
| 75 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/assets/lang/th_TH.ini` | Secreto en claro (password.) |
| 76 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/assets/lang/th_TH.ini` | Secreto en claro (Password) |
| 77 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/assets/lang/tr_TR.ini` | Secreto en claro (password.) |
| 78 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/assets/lang/tr_TR.ini` | Secreto en claro (Password) |
| 79 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/assets/lang/uk_UA.ini` | Secreto en claro (Password) |
| 80 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/assets/lang/vi_VN.ini` | Secreto en claro (password.) |
| 81 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/assets/lang/vi_VN.ini` | Secreto en claro (Password) |
| 82 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/assets/lang/zh_CN.ini` | Secreto en claro (password.) |
| 83 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/assets/lang/zh_TW.ini` | Secreto en claro (password.) |
| 84 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/old/lang/ar_AE.ini` | Secreto en claro (password.) |
| 85 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/old/lang/ar_AE.ini` | Secreto en claro (Password) |
| 86 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/old/lang/az_AZ.ini` | Secreto en claro (password.) |
| 87 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/old/lang/az_AZ.ini` | Secreto en claro (Password) |
| 88 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/old/lang/bg_BG.ini` | Secreto en claro (password.) |
| 89 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/old/lang/bg_BG.ini` | Secreto en claro (Password) |
| 90 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/old/lang/ca_ES.ini` | Secreto en claro (password.) |
| 91 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/old/lang/ca_ES.ini` | Secreto en claro (Password) |
| 92 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/old/lang/cz_CZ.ini` | Secreto en claro (password.) |
| 93 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/old/lang/cz_CZ.ini` | Secreto en claro (Password) |
| 94 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/old/lang/da_DK.ini` | Secreto en claro (password.) |
| 95 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/old/lang/da_DK.ini` | Secreto en claro (Password) |
| 96 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/old/lang/de_DE.ini` | Secreto en claro (password.) |
| 97 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/old/lang/de_DE.ini` | Secreto en claro (Password) |
| 98 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/old/lang/dr_ID.ini` | Secreto en claro (password.) |
| 99 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/old/lang/dr_ID.ini` | Secreto en claro (Password) |
| 100 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/old/lang/en_US.ini` | Secreto en claro (password.) |
| 101 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/old/lang/en_US.ini` | Secreto en claro (Password) |
| 102 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/old/lang/es_ES.ini` | Secreto en claro (password.) |
| 103 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/old/lang/es_ES.ini` | Secreto en claro (Password) |
| 104 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/old/lang/es_LA.ini` | Secreto en claro (Password) |
| 105 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/old/lang/fa_IR.ini` | Secreto en claro (password.) |
| 106 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/old/lang/fi_FI.ini` | Secreto en claro (password.) |
| 107 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/old/lang/fi_FI.ini` | Secreto en claro (Password) |
| 108 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/old/lang/fr_FR.ini` | Secreto en claro (password.) |
| 109 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/old/lang/fr_FR.ini` | Secreto en claro (Password) |
| 110 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/old/lang/gl_ES.ini` | Secreto en claro (password.) |
| 111 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/old/lang/gl_ES.ini` | Secreto en claro (Password) |
| 112 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/old/lang/gr_EL.ini` | Secreto en claro (password.) |
| 113 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/old/lang/gr_EL.ini` | Secreto en claro (Password) |
| 114 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/old/lang/he_IL.ini` | Secreto en claro (password.) |
| 115 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/old/lang/he_IL.ini` | Secreto en claro (Password) |
| 116 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/old/lang/he_IL_invert.ini` | Secreto en claro (password.) |
| 117 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/old/lang/he_IL_invert.ini` | Secreto en claro (Password) |
| 118 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/old/lang/hr_HR.ini` | Secreto en claro (password.) |
| 119 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/old/lang/hr_HR.ini` | Secreto en claro (Password) |
| 120 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/old/lang/hu_HU.ini` | Secreto en claro (Password) |
| 121 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/old/lang/id_ID.ini` | Secreto en claro (password.) |
| 122 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/old/lang/id_ID.ini` | Secreto en claro (Password) |
| 123 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/old/lang/it_IT.ini` | Secreto en claro (password.) |
| 124 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/old/lang/it_IT.ini` | Secreto en claro (Password) |
| 125 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/old/lang/ja_JP.ini` | Secreto en claro (password.) |
| 126 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/old/lang/ja_JP.ini` | Secreto en claro (Password) |
| 127 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/old/lang/jv_ID.ini` | Secreto en claro (password.) |
| 128 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/old/lang/jv_ID.ini` | Secreto en claro (Password) |
| 129 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/old/lang/ko_KR.ini` | Secreto en claro (password.) |
| 130 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/old/lang/ko_KR.ini` | Secreto en claro (Password) |
| 131 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/old/lang/ku_SO.ini` | Secreto en claro (password.) |
| 132 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/old/lang/ku_SO.ini` | Secreto en claro (Password) |
| 133 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/old/lang/lo_LA.ini` | Secreto en claro (password.) |
| 134 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/old/lang/lo_LA.ini` | Secreto en claro (Password) |
| 135 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/old/lang/lt-LT.ini` | Secreto en claro (password.) |
| 136 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/old/lang/lt-LT.ini` | Secreto en claro (Password) |
| 137 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/old/lang/ms_MY.ini` | Secreto en claro (password.) |
| 138 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/old/lang/ms_MY.ini` | Secreto en claro (Password) |
| 139 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/old/lang/nl_NL.ini` | Secreto en claro (password.) |
| 140 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/old/lang/nl_NL.ini` | Secreto en claro (Password) |
| 141 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/old/lang/no_NO.ini` | Secreto en claro (password.) |
| 142 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/old/lang/no_NO.ini` | Secreto en claro (Password) |
| 143 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/old/lang/pl_PL.ini` | Secreto en claro (password.) |
| 144 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/old/lang/pl_PL.ini` | Secreto en claro (Password) |
| 145 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/old/lang/pt_BR.ini` | Secreto en claro (password.) |
| 146 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/old/lang/pt_BR.ini` | Secreto en claro (Password) |
| 147 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/old/lang/pt_PT.ini` | Secreto en claro (Password) |
| 148 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/old/lang/ro_RO.ini` | Secreto en claro (password.) |
| 149 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/old/lang/ro_RO.ini` | Secreto en claro (Password) |
| 150 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/old/lang/ru_RU.ini` | Secreto en claro (Password) |
| 151 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/old/lang/sv_SE.ini` | Secreto en claro (password.) |
| 152 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/old/lang/sv_SE.ini` | Secreto en claro (Password) |
| 153 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/old/lang/tg_PH.ini` | Secreto en claro (password.) |
| 154 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/old/lang/tg_PH.ini` | Secreto en claro (Password) |
| 155 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/old/lang/th_TH.ini` | Secreto en claro (password.) |
| 156 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/old/lang/th_TH.ini` | Secreto en claro (Password) |
| 157 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/old/lang/tr_TR.ini` | Secreto en claro (password.) |
| 158 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/old/lang/tr_TR.ini` | Secreto en claro (Password) |
| 159 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/old/lang/uk_UA.ini` | Secreto en claro (Password) |
| 160 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/old/lang/vi_VN.ini` | Secreto en claro (password.) |
| 161 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/old/lang/vi_VN.ini` | Secreto en claro (Password) |
| 162 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/old/lang/zh_CN.ini` | Secreto en claro (password.) |
| 163 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/ppsspp/old/lang/zh_TW.ini` | Secreto en claro (password.) |
| 164 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/retro/system/PPSSPP/lang/ar_AE.ini` | Secreto en claro (password.) |
| 165 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/retro/system/PPSSPP/lang/ar_AE.ini` | Secreto en claro (Password) |
| 166 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/retro/system/PPSSPP/lang/az_AZ.ini` | Secreto en claro (password.) |
| 167 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/retro/system/PPSSPP/lang/az_AZ.ini` | Secreto en claro (Password) |
| 168 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/retro/system/PPSSPP/lang/bg_BG.ini` | Secreto en claro (password.) |
| 169 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/retro/system/PPSSPP/lang/bg_BG.ini` | Secreto en claro (Password) |
| 170 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/retro/system/PPSSPP/lang/ca_ES.ini` | Secreto en claro (password.) |
| 171 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/retro/system/PPSSPP/lang/ca_ES.ini` | Secreto en claro (Password) |
| 172 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/retro/system/PPSSPP/lang/cz_CZ.ini` | Secreto en claro (password.) |
| 173 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/retro/system/PPSSPP/lang/cz_CZ.ini` | Secreto en claro (Password) |
| 174 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/retro/system/PPSSPP/lang/da_DK.ini` | Secreto en claro (password.) |
| 175 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/retro/system/PPSSPP/lang/da_DK.ini` | Secreto en claro (Password) |
| 176 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/retro/system/PPSSPP/lang/de_DE.ini` | Secreto en claro (password.) |
| 177 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/retro/system/PPSSPP/lang/de_DE.ini` | Secreto en claro (Password) |
| 178 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/retro/system/PPSSPP/lang/dr_ID.ini` | Secreto en claro (password.) |
| 179 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/retro/system/PPSSPP/lang/dr_ID.ini` | Secreto en claro (Password) |
| 180 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/retro/system/PPSSPP/lang/en_US.ini` | Secreto en claro (password.) |
| 181 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/retro/system/PPSSPP/lang/en_US.ini` | Secreto en claro (Password) |
| 182 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/retro/system/PPSSPP/lang/es_ES.ini` | Secreto en claro (password.) |
| 183 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/retro/system/PPSSPP/lang/es_ES.ini` | Secreto en claro (Password) |
| 184 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/retro/system/PPSSPP/lang/es_LA.ini` | Secreto en claro (password.) |
| 185 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/retro/system/PPSSPP/lang/es_LA.ini` | Secreto en claro (Password) |
| 186 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/retro/system/PPSSPP/lang/fa_IR.ini` | Secreto en claro (password.) |
| 187 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/retro/system/PPSSPP/lang/fa_IR.ini` | Secreto en claro (Password) |
| 188 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/retro/system/PPSSPP/lang/fi_FI.ini` | Secreto en claro (password.) |
| 189 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/retro/system/PPSSPP/lang/fi_FI.ini` | Secreto en claro (Password) |
| 190 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/retro/system/PPSSPP/lang/fr_FR.ini` | Secreto en claro (password.) |
| 191 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/retro/system/PPSSPP/lang/fr_FR.ini` | Secreto en claro (Password) |
| 192 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/retro/system/PPSSPP/lang/gl_ES.ini` | Secreto en claro (password.) |
| 193 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/retro/system/PPSSPP/lang/gl_ES.ini` | Secreto en claro (Password) |
| 194 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/retro/system/PPSSPP/lang/gr_EL.ini` | Secreto en claro (password.) |
| 195 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/retro/system/PPSSPP/lang/gr_EL.ini` | Secreto en claro (Password) |
| 196 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/retro/system/PPSSPP/lang/he_IL.ini` | Secreto en claro (password.) |
| 197 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/retro/system/PPSSPP/lang/he_IL.ini` | Secreto en claro (Password) |
| 198 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/retro/system/PPSSPP/lang/he_IL_invert.ini` | Secreto en claro (password.) |
| 199 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/retro/system/PPSSPP/lang/he_IL_invert.ini` | Secreto en claro (Password) |
| 200 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/retro/system/PPSSPP/lang/hr_HR.ini` | Secreto en claro (password.) |
| 201 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/retro/system/PPSSPP/lang/hr_HR.ini` | Secreto en claro (Password) |
| 202 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/retro/system/PPSSPP/lang/hu_HU.ini` | Secreto en claro (password.) |
| 203 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/retro/system/PPSSPP/lang/hu_HU.ini` | Secreto en claro (Password) |
| 204 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/retro/system/PPSSPP/lang/id_ID.ini` | Secreto en claro (password.) |
| 205 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/retro/system/PPSSPP/lang/id_ID.ini` | Secreto en claro (Password) |
| 206 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/retro/system/PPSSPP/lang/it_IT.ini` | Secreto en claro (password.) |
| 207 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/retro/system/PPSSPP/lang/it_IT.ini` | Secreto en claro (Password) |
| 208 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/retro/system/PPSSPP/lang/ja_JP.ini` | Secreto en claro (password.) |
| 209 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/retro/system/PPSSPP/lang/ja_JP.ini` | Secreto en claro (Password) |
| 210 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/retro/system/PPSSPP/lang/jv_ID.ini` | Secreto en claro (password.) |
| 211 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/retro/system/PPSSPP/lang/jv_ID.ini` | Secreto en claro (Password) |
| 212 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/retro/system/PPSSPP/lang/ko_KR.ini` | Secreto en claro (password.) |
| 213 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/retro/system/PPSSPP/lang/ko_KR.ini` | Secreto en claro (Password) |
| 214 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/retro/system/PPSSPP/lang/lo_LA.ini` | Secreto en claro (password.) |
| 215 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/retro/system/PPSSPP/lang/lo_LA.ini` | Secreto en claro (Password) |
| 216 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/retro/system/PPSSPP/lang/lt-LT.ini` | Secreto en claro (password.) |
| 217 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/retro/system/PPSSPP/lang/lt-LT.ini` | Secreto en claro (Password) |
| 218 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/retro/system/PPSSPP/lang/ms_MY.ini` | Secreto en claro (password.) |
| 219 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/retro/system/PPSSPP/lang/ms_MY.ini` | Secreto en claro (Password) |
| 220 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/retro/system/PPSSPP/lang/nl_NL.ini` | Secreto en claro (password.) |
| 221 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/retro/system/PPSSPP/lang/nl_NL.ini` | Secreto en claro (Password) |
| 222 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/retro/system/PPSSPP/lang/no_NO.ini` | Secreto en claro (password.) |
| 223 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/retro/system/PPSSPP/lang/no_NO.ini` | Secreto en claro (Password) |
| 224 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/retro/system/PPSSPP/lang/pl_PL.ini` | Secreto en claro (password.) |
| 225 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/retro/system/PPSSPP/lang/pl_PL.ini` | Secreto en claro (Password) |
| 226 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/retro/system/PPSSPP/lang/pt_BR.ini` | Secreto en claro (password.) |
| 227 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/retro/system/PPSSPP/lang/pt_BR.ini` | Secreto en claro (Password) |
| 228 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/retro/system/PPSSPP/lang/pt_PT.ini` | Secreto en claro (password.) |
| 229 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/retro/system/PPSSPP/lang/pt_PT.ini` | Secreto en claro (Password) |
| 230 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/retro/system/PPSSPP/lang/ro_RO.ini` | Secreto en claro (password.) |
| 231 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/retro/system/PPSSPP/lang/ro_RO.ini` | Secreto en claro (Password) |
| 232 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/retro/system/PPSSPP/lang/ru_RU.ini` | Secreto en claro (password.) |
| 233 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/retro/system/PPSSPP/lang/ru_RU.ini` | Secreto en claro (Password) |
| 234 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/retro/system/PPSSPP/lang/sv_SE.ini` | Secreto en claro (password.) |
| 235 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/retro/system/PPSSPP/lang/sv_SE.ini` | Secreto en claro (Password) |
| 236 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/retro/system/PPSSPP/lang/tg_PH.ini` | Secreto en claro (password.) |
| 237 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/retro/system/PPSSPP/lang/tg_PH.ini` | Secreto en claro (Password) |
| 238 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/retro/system/PPSSPP/lang/th_TH.ini` | Secreto en claro (password.) |
| 239 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/retro/system/PPSSPP/lang/th_TH.ini` | Secreto en claro (Password) |
| 240 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/retro/system/PPSSPP/lang/tr_TR.ini` | Secreto en claro (password.) |
| 241 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/retro/system/PPSSPP/lang/tr_TR.ini` | Secreto en claro (Password) |
| 242 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/retro/system/PPSSPP/lang/uk_UA.ini` | Secreto en claro (password.) |
| 243 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/retro/system/PPSSPP/lang/uk_UA.ini` | Secreto en claro (Password) |
| 244 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/retro/system/PPSSPP/lang/vi_VN.ini` | Secreto en claro (password.) |
| 245 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/retro/system/PPSSPP/lang/vi_VN.ini` | Secreto en claro (Password) |
| 246 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/retro/system/PPSSPP/lang/zh_CN.ini` | Secreto en claro (password.) |
| 247 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/retro/system/PPSSPP/lang/zh_TW.ini` | Secreto en claro (password.) |
| 248 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/retro/system/imame4all/catver.ini` | Secreto en claro (secretag) |
| 249 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/retro/system/imame4all/catver.ini` | Secreto en claro (secretag) |
| 250 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/retro/system/mame2003/catver.ini` | Secreto en claro (secretab) |
| 251 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/retro/system/mame2003/catver.ini` | Secreto en claro (secretag) |
| 252 | high | M3-CRED-002 | M3 | `/mnt/vendor/deep/retro/system/mame2010/cheat-origin-docs-and-credits.txt` | Secreto en claro (secretab) |
| 253 | high | M3-KEY-001 | M3 | `/etc/ssh/ssh_host_ecdsa_key` | Clave privada embebida (OPENSSH PRIVATE KEY) |
| 254 | high | M3-KEY-001 | M3 | `/etc/ssh/ssh_host_ed25519_key` | Clave privada embebida (OPENSSH PRIVATE KEY) |
| 255 | high | M3-KEY-001 | M3 | `/etc/ssh/ssh_host_rsa_key` | Clave privada embebida (OPENSSH PRIVATE KEY) |
| 256 | high | M3-KEY-001 | M3 | `/usr/lib/aarch64-linux-gnu/libgnutls.so.30.31.0` | Clave privada embebida (DSA PRIVATE KEY, EC PRIVATE KEY, PRIVATE KEY, RSA PRIVATE KEY) |
| 257 | high | M3-OTA-001 | M3 | `/mnt/mod/update/mod/main.py` | Actualización instalada sin verificar la firma |
| 258 | high | M3-OTA-001 | M3 | `/mnt/mod/update/mod/update.py` | Actualización instalada sin verificar la firma |
| 259 | high | M3-PERM-002 | M3 | `/etc/chatscripts` | Directorio escribible por todos |
| 260 | high | M3-PERM-002 | M3 | `/etc/chatscripts/gprs` | Fichero escribible por todos |
| 261 | high | M3-PERM-002 | M3 | `/etc/chatscripts/pap` | Fichero escribible por todos |
| 262 | high | M3-PERM-002 | M3 | `/etc/chatscripts/provider` | Fichero escribible por todos |
| 263 | high | M3-PERM-002 | M3 | `/etc/polkit-1/localauthority` | Directorio escribible por todos |
| 264 | high | M3-PERM-002 | M3 | `/etc/polkit-1/localauthority/10-vendor.d` | Directorio escribible por todos |
| 265 | high | M3-PERM-002 | M3 | `/etc/polkit-1/localauthority/20-org.d` | Directorio escribible por todos |
| 266 | high | M3-PERM-002 | M3 | `/etc/polkit-1/localauthority/30-site.d` | Directorio escribible por todos |
| 267 | high | M3-PERM-002 | M3 | `/etc/polkit-1/localauthority/50-local.d` | Directorio escribible por todos |
| 268 | high | M3-PERM-002 | M3 | `/etc/polkit-1/localauthority/90-mandatory.d` | Directorio escribible por todos |
| 269 | high | M3-PERM-002 | M3 | `/etc/ppp/peers` | Directorio escribible por todos |
| 270 | high | M3-PERM-002 | M3 | `/etc/ppp/peers/provider` | Fichero escribible por todos |
| 271 | high | M3-PERM-002 | M3 | `/etc/ssl/private` | Directorio escribible por todos |
| 272 | high | M3-PERM-002 | M3 | `/mnt/mod/ctrl/RA_launch.sh` | Script o biblioteca escribible por todos |
| 273 | high | M3-PERM-002 | M3 | `/mnt/mod/ctrl/autocore.sh` | Script o biblioteca escribible por todos |
| 274 | high | M3-PERM-002 | M3 | `/mnt/mod/ctrl/bezels.sh` | Script o biblioteca escribible por todos |
| 275 | high | M3-PERM-002 | M3 | `/mnt/mod/ctrl/pwr_new.sh` | Script o biblioteca escribible por todos |
| 276 | high | M3-PERM-002 | M3 | `/mnt/mod/ctrl/random.sh` | Script o biblioteca escribible por todos |
| 277 | high | M3-PERM-002 | M3 | `/mnt/mod/ctrl/shaders.sh` | Script o biblioteca escribible por todos |
| 278 | high | M3-PERM-002 | M3 | `/mnt/mod/update/mod/graphic.py` | Script o biblioteca escribible por todos |
| 279 | high | M3-PERM-002 | M3 | `/mnt/mod/update/mod/input.py` | Script o biblioteca escribible por todos |
| 280 | high | M3-PERM-002 | M3 | `/mnt/mod/update/mod/language.py` | Script o biblioteca escribible por todos |
| 281 | high | M3-PERM-002 | M3 | `/mnt/mod/update/mod/main.py` | Script o biblioteca escribible por todos |
| 282 | high | M3-PERM-002 | M3 | `/mnt/mod/update/mod/update.py` | Script o biblioteca escribible por todos |
| 283 | high | M3-PERM-002 | M3 | `/mnt/mod/update/update.sh` | Script o biblioteca escribible por todos |
| 284 | high | M3-PERM-002 | M3 | `/root` | Directorio escribible por todos |
| 285 | high | M3-PERM-002 | M3 | `/root/.bash_history` | Fichero escribible por todos |
| 286 | high | M3-PERM-002 | M3 | `/root/.bashrc` | Fichero escribible por todos |
| 287 | high | M3-PERM-002 | M3 | `/root/.profile` | Fichero escribible por todos |
| 288 | high | M3-PERM-002 | M3 | `/root/.viminfo` | Fichero escribible por todos |
| 289 | high | M3-PERM-002 | M3 | `/usr/bin/evtest` | Fichero escribible por todos |
| 290 | high | M3-PERM-002 | M3 | `/usr/bin/mpv` | Fichero escribible por todos |
| 291 | high | M3-PERM-002 | M3 | `/usr/bin/unzip` | Fichero escribible por todos |
| 292 | high | M3-PERM-002 | M3 | `/usr/bin/zip` | Fichero escribible por todos |
| 293 | high | M3-PERM-002 | M3 | `/usr/lib/aarch64-linux-gnu/libjpeg.so.62` | Fichero escribible por todos |
| 294 | high | M3-PERM-002 | M3 | `/usr/lib/libass.so.9` | Fichero escribible por todos |
| 295 | high | M3-PERM-002 | M3 | `/usr/lib/libavcodec.so.58` | Fichero escribible por todos |
| 296 | high | M3-PERM-002 | M3 | `/usr/lib/libavdevice.so.58` | Fichero escribible por todos |
| 297 | high | M3-PERM-002 | M3 | `/usr/lib/libavfilter.so.7` | Fichero escribible por todos |
| 298 | high | M3-PERM-002 | M3 | `/usr/lib/libavformat.so.58` | Fichero escribible por todos |
| 299 | high | M3-PERM-002 | M3 | `/usr/lib/libavutil.so.56` | Fichero escribible por todos |
| 300 | high | M3-PERM-002 | M3 | `/usr/lib/libcrypto.so.1.1` | Fichero escribible por todos |
| 301 | high | M3-PERM-002 | M3 | `/usr/lib/libdav1d.so.6` | Fichero escribible por todos |
| 302 | high | M3-PERM-002 | M3 | `/usr/lib/libluajit-5.1.so.2` | Fichero escribible por todos |
| 303 | high | M3-PERM-002 | M3 | `/usr/lib/libspeex.so.1` | Fichero escribible por todos |
| 304 | high | M3-PERM-002 | M3 | `/usr/lib/libssl.so.1.1` | Fichero escribible por todos |
| 305 | high | M3-PERM-002 | M3 | `/usr/lib/libswresample.so.3` | Fichero escribible por todos |
| 306 | high | M3-PERM-002 | M3 | `/usr/lib/libswscale.so.5` | Fichero escribible por todos |
| 307 | high | M3-PERM-002 | M3 | `/usr/lib/modules` | Directorio escribible por todos |
| 308 | high | M3-PERM-002 | M3 | `/mnt/vendor/bin/video/FFplay.sh` | Script o biblioteca escribible por todos |
| 309 | high | M3-PERM-002 | M3 | `/mnt/vendor/ctrl/cpu_setting.sh` | Script o biblioteca escribible por todos |
| 310 | high | M3-PERM-002 | M3 | `/mnt/vendor/ctrl/forceOS.sh` | Script o biblioteca escribible por todos |
| 311 | high | M3-PERM-002 | M3 | `/mnt/vendor/ctrl/loadapp.sh` | Script o biblioteca escribible por todos |
| 312 | high | M3-PERM-002 | M3 | `/mnt/vendor/ctrl/mmc.sh` | Script o biblioteca escribible por todos |
| 313 | high | M3-PERM-002 | M3 | `/mnt/vendor/ctrl/mmc_new.sh` | Script o biblioteca escribible por todos |
| 314 | high | M3-PERM-002 | M3 | `/mnt/vendor/ctrl/moto.sh` | Script o biblioteca escribible por todos |
| 315 | high | M3-PERM-002 | M3 | `/mnt/vendor/ctrl/ntpd.sh` | Script o biblioteca escribible por todos |
| 316 | high | M3-PERM-002 | M3 | `/mnt/vendor/ctrl/pwr_new.sh` | Script o biblioteca escribible por todos |
| 317 | high | M3-PERM-002 | M3 | `/mnt/vendor/ctrl/setBluetooth.sh` | Script o biblioteca escribible por todos |
| 318 | high | M3-PERM-002 | M3 | `/mnt/vendor/ctrl/setMusic.sh` | Script o biblioteca escribible por todos |
| 319 | high | M3-PERM-002 | M3 | `/mnt/vendor/ctrl/setNDS.sh` | Script o biblioteca escribible por todos |
| 320 | high | M3-PERM-002 | M3 | `/mnt/vendor/ctrl/setPSP.sh` | Script o biblioteca escribible por todos |
| 321 | high | M3-PERM-002 | M3 | `/mnt/vendor/ctrl/setRA.sh` | Script o biblioteca escribible por todos |
| 322 | high | M3-PERM-002 | M3 | `/mnt/vendor/ctrl/udisk.sh` | Script o biblioteca escribible por todos |
| 323 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/drastic-modify/launch.sh` | Script o biblioteca escribible por todos |
| 324 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/emuJava/jdk/lib/libaudio.so` | Script o biblioteca escribible por todos |
| 325 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/emuJava/jdk/lib/libawt.so` | Script o biblioteca escribible por todos |
| 326 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/emuJava/jdk/lib/libawt_headless.so` | Script o biblioteca escribible por todos |
| 327 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/emuJava/jdk/lib/libdt_socket.so` | Script o biblioteca escribible por todos |
| 328 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/emuJava/jdk/lib/libextnet.so` | Script o biblioteca escribible por todos |
| 329 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/emuJava/jdk/lib/libfontmanager.so` | Script o biblioteca escribible por todos |
| 330 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/emuJava/jdk/lib/libfreetype.so` | Script o biblioteca escribible por todos |
| 331 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/emuJava/jdk/lib/libinstrument.so` | Script o biblioteca escribible por todos |
| 332 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/emuJava/jdk/lib/libj2gss.so` | Script o biblioteca escribible por todos |
| 333 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/emuJava/jdk/lib/libj2pcsc.so` | Script o biblioteca escribible por todos |
| 334 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/emuJava/jdk/lib/libj2pkcs11.so` | Script o biblioteca escribible por todos |
| 335 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/emuJava/jdk/lib/libjaas.so` | Script o biblioteca escribible por todos |
| 336 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/emuJava/jdk/lib/libjava.so` | Script o biblioteca escribible por todos |
| 337 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/emuJava/jdk/lib/libjavajpeg.so` | Script o biblioteca escribible por todos |
| 338 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/emuJava/jdk/lib/libjdwp.so` | Script o biblioteca escribible por todos |
| 339 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/emuJava/jdk/lib/libjimage.so` | Script o biblioteca escribible por todos |
| 340 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/emuJava/jdk/lib/libjli.so` | Script o biblioteca escribible por todos |
| 341 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/emuJava/jdk/lib/libjsig.so` | Script o biblioteca escribible por todos |
| 342 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/emuJava/jdk/lib/libjsound.so` | Script o biblioteca escribible por todos |
| 343 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/emuJava/jdk/lib/liblcms.so` | Script o biblioteca escribible por todos |
| 344 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/emuJava/jdk/lib/liblwjgl.so` | Script o biblioteca escribible por todos |
| 345 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/emuJava/jdk/lib/liblwjgl_opengles.so` | Script o biblioteca escribible por todos |
| 346 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/emuJava/jdk/lib/libm3g.so` | Script o biblioteca escribible por todos |
| 347 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/emuJava/jdk/lib/libmanagement.so` | Script o biblioteca escribible por todos |
| 348 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/emuJava/jdk/lib/libmanagement_agent.so` | Script o biblioteca escribible por todos |
| 349 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/emuJava/jdk/lib/libmanagement_ext.so` | Script o biblioteca escribible por todos |
| 350 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/emuJava/jdk/lib/libmicro3d.so` | Script o biblioteca escribible por todos |
| 351 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/emuJava/jdk/lib/libmlib_image.so` | Script o biblioteca escribible por todos |
| 352 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/emuJava/jdk/lib/libnet.so` | Script o biblioteca escribible por todos |
| 353 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/emuJava/jdk/lib/libnio.so` | Script o biblioteca escribible por todos |
| 354 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/emuJava/jdk/lib/libprefs.so` | Script o biblioteca escribible por todos |
| 355 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/emuJava/jdk/lib/librmi.so` | Script o biblioteca escribible por todos |
| 356 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/emuJava/jdk/lib/libsctp.so` | Script o biblioteca escribible por todos |
| 357 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/emuJava/jdk/lib/libsyslookup.so` | Script o biblioteca escribible por todos |
| 358 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/emuJava/jdk/lib/libverify.so` | Script o biblioteca escribible por todos |
| 359 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/emuJava/jdk/lib/libzip.so` | Script o biblioteca escribible por todos |
| 360 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/emuJava/jdk/lib/server/libjsig.so` | Script o biblioteca escribible por todos |
| 361 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/emuJava/jdk/lib/server/libjvm.so` | Script o biblioteca escribible por todos |
| 362 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/emuJava/launch.sh` | Script o biblioteca escribible por todos |
| 363 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/openBOR/scripts/openbor.sh` | Script o biblioteca escribible por todos |
| 364 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/retro/assets/xmb/NPMApng2PMApng.py` | Script o biblioteca escribible por todos |
| 365 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/retro/assets/xmb/convert.sh` | Script o biblioteca escribible por todos |
| 366 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/retro/cores/2048_libretro.so` | Script o biblioteca escribible por todos |
| 367 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/retro/cores/3dengine_libretro.so` | Script o biblioteca escribible por todos |
| 368 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/retro/cores/a5200_libretro.so` | Script o biblioteca escribible por todos |
| 369 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/retro/cores/atari800_libretro.so` | Script o biblioteca escribible por todos |
| 370 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/retro/cores/bluemsx_libretro.so` | Script o biblioteca escribible por todos |
| 371 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/retro/cores/cannonball_libretro.so` | Script o biblioteca escribible por todos |
| 372 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/retro/cores/dinothawr_libretro.so` | Script o biblioteca escribible por todos |
| 373 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/retro/cores/dosbox_pure_libretro.so` | Script o biblioteca escribible por todos |
| 374 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/retro/cores/easyrpg_libretro.so` | Script o biblioteca escribible por todos |
| 375 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/retro/cores/ecwolf_libretro.so` | Script o biblioteca escribible por todos |
| 376 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/retro/cores/fake08_libretro.so` | Script o biblioteca escribible por todos |
| 377 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/retro/cores/fbalpha2012_G_libretro.so` | Script o biblioteca escribible por todos |
| 378 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/retro/cores/fbalpha2012_cps1_libretro.so` | Script o biblioteca escribible por todos |
| 379 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/retro/cores/fbalpha2012_cps2_libretro.so` | Script o biblioteca escribible por todos |
| 380 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/retro/cores/fbalpha2012_cps3_libretro.so` | Script o biblioteca escribible por todos |
| 381 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/retro/cores/fbalpha2012_libretro.so` | Script o biblioteca escribible por todos |
| 382 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/retro/cores/fbalpha2012_neogeo_libretro.so` | Script o biblioteca escribible por todos |
| 383 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/retro/cores/fbalpha2016_libretro.so` | Script o biblioteca escribible por todos |
| 384 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/retro/cores/fbalpha2018_libretro.so` | Script o biblioteca escribible por todos |
| 385 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/retro/cores/fbalpha_libretro.so` | Script o biblioteca escribible por todos |
| 386 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/retro/cores/fbneo_G_libretro.so` | Script o biblioteca escribible por todos |
| 387 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/retro/cores/fbneo_libretro.so` | Script o biblioteca escribible por todos |
| 388 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/retro/cores/fceumm_libretro.so` | Script o biblioteca escribible por todos |
| 389 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/retro/cores/flycast_libretro.so` | Script o biblioteca escribible por todos |
| 390 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/retro/cores/flycast_xtreme_libretro.so` | Script o biblioteca escribible por todos |
| 391 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/retro/cores/gambatte_libretro.so` | Script o biblioteca escribible por todos |
| 392 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/retro/cores/gearboy_libretro.so` | Script o biblioteca escribible por todos |
| 393 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/retro/cores/genesis_plus_gx_libretro.so` | Script o biblioteca escribible por todos |
| 394 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/retro/cores/gpsp_libretro.so` | Script o biblioteca escribible por todos |
| 395 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/retro/cores/gw_libretro.so` | Script o biblioteca escribible por todos |
| 396 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/retro/cores/handy_libretro.so` | Script o biblioteca escribible por todos |
| 397 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/retro/cores/hatari_libretro.so` | Script o biblioteca escribible por todos |
| 398 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/retro/cores/mame2000_libretro.so` | Script o biblioteca escribible por todos |
| 399 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/retro/cores/mame2003_plus_G_libretro.so` | Script o biblioteca escribible por todos |
| 400 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/retro/cores/mame2003_plus_libretro.so` | Script o biblioteca escribible por todos |
| 401 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/retro/cores/mame2003_xtreme_libretro.so` | Script o biblioteca escribible por todos |
| 402 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/retro/cores/mame2010_libretro.so` | Script o biblioteca escribible por todos |
| 403 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/retro/cores/mame2022xtreme_libretro.so` | Script o biblioteca escribible por todos |
| 404 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/retro/cores/mednafen_ngp_libretro.so` | Script o biblioteca escribible por todos |
| 405 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/retro/cores/mednafen_pce_fast_libretro.so` | Script o biblioteca escribible por todos |
| 406 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/retro/cores/mednafen_vb_libretro.so` | Script o biblioteca escribible por todos |
| 407 | high | M3-PERM-002 | M3 | `/mnt/vendor/deep/retro/cores/mednafen_wswan_libretro.so` | Script o biblioteca escribible por todos |
| 408 | medium | M3-OTA-001 | M3 | `/mnt/mod/update/mod/update.py` | El actualizador deja ficheros escribibles por todos (777) |
| 409 | medium | M3-OTA-001 | M3 | `/mnt/mod/update/mod/update.py` | El actualizador desactiva las actualizaciones de seguridad |
| 410 | medium | M3-PERM-001 | M3 | `/usr/lib/openssh/ssh-keysign` | Binario setuid: ssh-keysign |
| 411 | medium | M3-PERM-001 | M3 | `/usr/lib/snapd/snap-confine` | Binario setuid: snap-confine |
| 412 | medium | M3-PERM-002 | M3 | `/emuelec` | Directorio escribible por todos |
| 413 | medium | M3-PERM-002 | M3 | `/emuelec/configs` | Directorio escribible por todos |
| 414 | medium | M3-PERM-002 | M3 | `/emuelec/configs/gptokeyb` | Directorio escribible por todos |
| 415 | medium | M3-PERM-002 | M3 | `/emuelec/configs/gptokeyb/default.gptk` | Fichero escribible por todos |
| 416 | medium | M3-PERM-002 | M3 | `/emuelec/configs/gptokeyb/solarus-run.gptk` | Fichero escribible por todos |
| 417 | medium | M3-PERM-002 | M3 | `/emuelec/saturn` | Directorio escribible por todos |
| 418 | medium | M3-PERM-002 | M3 | `/emuelec/saturn/input.cfg` | Fichero escribible por todos |
| 419 | medium | M3-PERM-002 | M3 | `/mnt` | Directorio escribible por todos |
| 420 | medium | M3-PERM-002 | M3 | `/mnt/mod/ctrl/apps` | Fichero escribible por todos |
| 421 | medium | M3-PERM-002 | M3 | `/mnt/mod/ctrl/autostart` | Fichero escribible por todos |
| 422 | medium | M3-PERM-002 | M3 | `/mnt/mod/ctrl/configs` | Directorio escribible por todos |
| 423 | medium | M3-PERM-002 | M3 | `/mnt/mod/ctrl/joy` | Fichero escribible por todos |
| 424 | medium | M3-PERM-002 | M3 | `/mnt/mod/ctrl/joyguid` | Fichero escribible por todos |
| 425 | medium | M3-PERM-002 | M3 | `/mnt/mod/ctrl/lastgame` | Fichero escribible por todos |
| 426 | medium | M3-PERM-002 | M3 | `/mnt/mod/ctrl/load` | Fichero escribible por todos |
| 427 | medium | M3-PERM-002 | M3 | `/mnt/mod/ctrl/ndscheat` | Fichero escribible por todos |
| 428 | medium | M3-PERM-002 | M3 | `/mnt/mod/ctrl/printstr` | Fichero escribible por todos |
| 429 | medium | M3-PERM-002 | M3 | `/mnt/mod/ctrl/res` | Directorio escribible por todos |
| 430 | medium | M3-PERM-002 | M3 | `/mnt/mod/ctrl/spy` | Fichero escribible por todos |
| 431 | medium | M3-PERM-002 | M3 | `/mnt/mod/ctrl/sw` | Fichero escribible por todos |
| 432 | medium | M3-PERM-002 | M3 | `/mnt/mod/ctrl/tips` | Fichero escribible por todos |
| 433 | medium | M3-PERM-002 | M3 | `/mnt/mod/ctrl/unzip` | Fichero escribible por todos |
| 434 | medium | M3-PERM-002 | M3 | `/mnt/mod/ctrl/volumeCtrl.dge` | Fichero escribible por todos |
| 435 | medium | M3-PERM-002 | M3 | `/mnt/mod/ctrl/zip` | Fichero escribible por todos |
| 436 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod` | Directorio escribible por todos |
| 437 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/__pycache__` | Directorio escribible por todos |
| 438 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/__pycache__/graphic.cpython-310.pyc` | Fichero escribible por todos |
| 439 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/__pycache__/input.cpython-310.pyc` | Fichero escribible por todos |
| 440 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/__pycache__/language.cpython-310.pyc` | Fichero escribible por todos |
| 441 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/__pycache__/main.cpython-310.pyc` | Fichero escribible por todos |
| 442 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/__pycache__/update.cpython-310.pyc` | Fichero escribible por todos |
| 443 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/data` | Directorio escribible por todos |
| 444 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/data/35.dep` | Fichero escribible por todos |
| 445 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/data/Roms.dep` | Fichero escribible por todos |
| 446 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/data/apps.dep` | Fichero escribible por todos |
| 447 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/data/hdmi.dep` | Fichero escribible por todos |
| 448 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/data/mnt.dep` | Fichero escribible por todos |
| 449 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/data/psp.dep` | Fichero escribible por todos |
| 450 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/data/shader.dep` | Fichero escribible por todos |
| 451 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/data/usr.dep` | Fichero escribible por todos |
| 452 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/lang` | Directorio escribible por todos |
| 453 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/lang/de_DE.json` | Fichero escribible por todos |
| 454 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/lang/en_US.json` | Fichero escribible por todos |
| 455 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/lang/es_LA.json` | Fichero escribible por todos |
| 456 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/lang/fr_FR.json` | Fichero escribible por todos |
| 457 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/lang/ja_JP.json` | Fichero escribible por todos |
| 458 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/lang/ko_KR.json` | Fichero escribible por todos |
| 459 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/lang/pt_BR.json` | Fichero escribible por todos |
| 460 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/lang/ru_RU.json` | Fichero escribible por todos |
| 461 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/lang/zh_CN.json` | Fichero escribible por todos |
| 462 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/lang/zh_TW.json` | Fichero escribible por todos |
| 463 | medium | M3-SVC-001 | M3 | `/etc/init.d/ssh` | Servicio remoto en el arranque: sshd |
| 464 | medium | M3-SVC-001 | M3 | `/etc/systemd/system/multi-user.target.wants/ssh.service` | Servicio remoto habilitado en systemd: ssh.service |
| 465 | low | M3-KEY-001 | M3 | `/usr/lib/python3/dist-packages/Cryptodome/SelfTest/Cipher/test_pkcs1_15.py` | Clave privada embebida (RSA PRIVATE KEY) |
| 466 | low | M3-KEY-001 | M3 | `/usr/lib/python3/dist-packages/Cryptodome/SelfTest/PublicKey/test_import_DSA.py` | Clave privada embebida (DSA PRIVATE KEY, ENCRYPTED PRIVATE KEY, PRIVATE KEY) |
| 467 | low | M3-KEY-001 | M3 | `/usr/lib/python3/dist-packages/Cryptodome/SelfTest/PublicKey/test_import_ECC.py` | Clave privada embebida (EC PRIVATE KEY) |
| 468 | low | M3-KEY-001 | M3 | `/usr/lib/python3/dist-packages/Cryptodome/SelfTest/PublicKey/test_import_RSA.py` | Clave privada embebida (ENCRYPTED PRIVATE KEY, PRIVATE KEY, RSA PRIVATE KEY) |
| 469 | low | M3-KEY-001 | M3 | `/usr/share/doc/libio-socket-ssl-perl/examples/simulate_proxy.pl` | Clave privada embebida (PRIVATE KEY) |
| 470 | low | M3-KEY-001 | M3 | `/usr/share/doc/libnet-ssleay-perl/examples/server_key.pem` | Clave privada embebida (RSA PRIVATE KEY) |
| 471 | low | M3-PERM-001 | M3 | `/usr/bin/fusermount3` | Binario setuid: fusermount3 |
| 472 | low | M3-PERM-001 | M3 | `/usr/bin/ssh-agent` | Binario setgid: ssh-agent |
| 473 | low | M3-PERM-001 | M3 | `/usr/bin/write.ul` | Binario setgid: write.ul |
| 474 | info | M3-PERM-002 | M3 | `/` | Más rutas escribibles por todos |
| 475 | info | M3-PERM-002 | M3 | `/` | Más rutas escribibles por todos |

### 1. [HIGH] Secreto en claro (wpa_passphrase)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/etc/hostapd/hostapd.conf`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 17: wpa_passphrase = 12****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 2. [HIGH] Secreto en claro (secret)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/etc/ssl/openssl.cnf`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 351: secret = pa******** (10 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 3. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/assets/lang/ar_AE.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 430: password. = Fa**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 4. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/assets/lang/ar_AE.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 463: Password = كل** (4 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 5. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/assets/lang/az_AZ.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 426: password. = Gi*** (5 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 6. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/assets/lang/az_AZ.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 459: Password = Ke*** (5 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 7. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/assets/lang/be_BY.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 421: password. = Fa**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 8. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/assets/lang/be_BY.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 455: Password = Па**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 9. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/assets/lang/bg_BG.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 422: password. = Fa**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 10. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/assets/lang/bg_BG.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 455: Password = Па**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 11. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/assets/lang/ca_ES.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 422: password. = Fa**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 12. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/assets/lang/ca_ES.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 455: Password = Pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 13. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/assets/lang/cz_CZ.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 422: password. = Fa**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 14. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/assets/lang/cz_CZ.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 455: Password = Pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 15. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/assets/lang/da_DK.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 422: password. = Fa**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 16. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/assets/lang/da_DK.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 455: Password = Pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 17. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/assets/lang/de_DE.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 415: password. = An******* (9 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 18. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/assets/lang/de_DE.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 447: Password = Pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 19. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/assets/lang/dr_ID.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 422: password. = Fa**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 20. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/assets/lang/dr_ID.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 455: Password = Pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 21. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/assets/lang/en_US.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 445: password. = Fa**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 22. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/assets/lang/en_US.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 479: Password = Pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 23. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/assets/lang/es_ES.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 456: Password = Co******** (10 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 24. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/assets/lang/es_LA.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 455: Password = Pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 25. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/assets/lang/fa_IR.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 422: password. = ور** (4 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 26. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/assets/lang/fi_FI.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 422: password. = Ki******** (13 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 27. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/assets/lang/fi_FI.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 455: Password = Sa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 28. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/assets/lang/fr_FR.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 422: password. = Fa**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 29. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/assets/lang/fr_FR.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 455: Password = Pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 30. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/assets/lang/gl_ES.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 422: password. = Fa**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 31. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/assets/lang/gl_ES.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 455: Password = Pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 32. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/assets/lang/gr_EL.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 422: password. = Fa**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 33. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/assets/lang/gr_EL.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 455: Password = Pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 34. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/assets/lang/he_IL.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 422: password. = Fa**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 35. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/assets/lang/he_IL.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 455: Password = Pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 36. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/assets/lang/he_IL_invert.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 422: password. = Fa**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 37. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/assets/lang/he_IL_invert.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 453: Password = Pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 38. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/assets/lang/hr_HR.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 422: password. = Fa**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 39. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/assets/lang/hr_HR.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 455: Password = Pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 40. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/assets/lang/hu_HU.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 455: Password = Pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 41. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/assets/lang/id_ID.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 422: password. = Ga*** (5 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 42. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/assets/lang/id_ID.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 455: Password = Ka** (4 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 43. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/assets/lang/it_IT.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 422: password. = Ac***** (7 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 44. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/assets/lang/it_IT.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 455: Password = Pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 45. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/assets/lang/ja_JP.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 422: password. = ログ******** (33 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 46. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/assets/lang/ja_JP.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 455: Password = パス*** (5 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 47. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/assets/lang/jv_ID.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 422: password. = Fa**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 48. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/assets/lang/jv_ID.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 455: Password = Pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 49. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/assets/lang/ko_KR.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 421: password. = 로그** (4 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 50. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/assets/lang/ko_KR.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 455: Password = 비밀** (4 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 51. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/assets/lang/ku_SO.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 435: password. = Fa**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 52. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/assets/lang/ku_SO.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 469: Password = وش** (4 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 53. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/assets/lang/lo_LA.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 422: password. = Fa**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 54. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/assets/lang/lo_LA.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 455: Password = Pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 55. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/assets/lang/lt-LT.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 422: password. = Fa**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 56. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/assets/lang/lt-LT.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 455: Password = Pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 57. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/assets/lang/ms_MY.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 422: password. = Fa**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 58. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/assets/lang/ms_MY.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 455: Password = Pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 59. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/assets/lang/nl_NL.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 422: password. = Fa**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 60. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/assets/lang/nl_NL.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 455: Password = Pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 61. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/assets/lang/no_NO.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 422: password. = Fa**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 62. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/assets/lang/no_NO.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 455: Password = Pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 63. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/assets/lang/pl_PL.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 420: password. = Lo******* (9 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 64. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/assets/lang/pl_PL.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 453: Password = Ha*** (5 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 65. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/assets/lang/pt_BR.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 444: password. = Fa**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 66. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/assets/lang/pt_BR.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 478: Password = Se*** (5 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 67. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/assets/lang/pt_PT.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 479: Password = Pa******** (13 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 68. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/assets/lang/ro_RO.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 423: password. = Fa**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 69. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/assets/lang/ro_RO.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 456: Password = Pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 70. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/assets/lang/ru_RU.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 455: Password = Па**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 71. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/assets/lang/sv_SE.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 423: password. = Mi******** (12 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 72. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/assets/lang/sv_SE.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 456: Password = Lö****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 73. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/assets/lang/tg_PH.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 423: password. = Hi*** (5 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 74. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/assets/lang/tg_PH.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 456: Password = Pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 75. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/assets/lang/th_TH.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 438: password. = ล้******** (22 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 76. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/assets/lang/th_TH.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 471: Password = รห****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 77. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/assets/lang/tr_TR.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 424: password. = Gi*** (5 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 78. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/assets/lang/tr_TR.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 457: Password = Şi*** (5 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 79. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/assets/lang/uk_UA.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 455: Password = Па**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 80. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/assets/lang/vi_VN.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 422: password. = Fa**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 81. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/assets/lang/vi_VN.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 455: Password = Pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 82. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/assets/lang/zh_CN.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 422: password. = 无法******** (12 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 83. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/assets/lang/zh_TW.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 422: password. = 無法******** (19 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 84. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/old/lang/ar_AE.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 410: password. = Fa**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 85. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/old/lang/ar_AE.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 439: Password = كل** (4 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 86. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/old/lang/az_AZ.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 402: password. = Fa**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 87. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/old/lang/az_AZ.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 431: Password = Pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 88. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/old/lang/bg_BG.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 402: password. = Fa**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 89. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/old/lang/bg_BG.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 431: Password = Pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 90. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/old/lang/ca_ES.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 402: password. = Fa**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 91. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/old/lang/ca_ES.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 431: Password = Pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 92. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/old/lang/cz_CZ.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 402: password. = Fa**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 93. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/old/lang/cz_CZ.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 431: Password = Pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 94. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/old/lang/da_DK.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 402: password. = Fa**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 95. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/old/lang/da_DK.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 431: Password = Pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 96. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/old/lang/de_DE.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 402: password. = Fa**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 97. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/old/lang/de_DE.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 431: Password = Pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 98. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/old/lang/dr_ID.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 402: password. = Fa**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 99. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/old/lang/dr_ID.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 431: Password = Pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 100. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/old/lang/en_US.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 425: password. = Fa**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 101. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/old/lang/en_US.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 455: Password = Pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 102. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/old/lang/es_ES.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 402: password. = Er*** (5 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 103. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/old/lang/es_ES.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 431: Password = Pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 104. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/old/lang/es_LA.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 431: Password = Pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 105. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/old/lang/fa_IR.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 402: password. = ور** (4 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 106. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/old/lang/fi_FI.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 402: password. = Fa**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 107. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/old/lang/fi_FI.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 431: Password = Pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 108. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/old/lang/fr_FR.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 402: password. = Fa**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 109. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/old/lang/fr_FR.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 431: Password = Pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 110. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/old/lang/gl_ES.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 402: password. = Fa**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 111. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/old/lang/gl_ES.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 431: Password = Pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 112. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/old/lang/gr_EL.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 402: password. = Fa**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 113. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/old/lang/gr_EL.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 431: Password = Pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 114. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/old/lang/he_IL.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 402: password. = Fa**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 115. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/old/lang/he_IL.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 431: Password = Pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 116. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/old/lang/he_IL_invert.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 402: password. = Fa**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 117. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/old/lang/he_IL_invert.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 431: Password = Pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 118. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/old/lang/hr_HR.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 402: password. = Fa**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 119. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/old/lang/hr_HR.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 431: Password = Pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 120. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/old/lang/hu_HU.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 431: Password = Pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 121. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/old/lang/id_ID.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 402: password. = Ga*** (5 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 122. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/old/lang/id_ID.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 431: Password = Ka** (4 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 123. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/old/lang/it_IT.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 402: password. = Ac***** (7 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 124. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/old/lang/it_IT.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 431: Password = Pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 125. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/old/lang/ja_JP.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 402: password. = ログ******** (33 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 126. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/old/lang/ja_JP.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 431: Password = パス*** (5 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 127. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/old/lang/jv_ID.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 402: password. = Fa**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 128. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/old/lang/jv_ID.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 431: Password = Pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 129. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/old/lang/ko_KR.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 401: password. = 로그** (4 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 130. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/old/lang/ko_KR.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 431: Password = 비밀** (4 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 131. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/old/lang/ku_SO.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 415: password. = Fa**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 132. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/old/lang/ku_SO.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 445: Password = وش** (4 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 133. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/old/lang/lo_LA.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 402: password. = Fa**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 134. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/old/lang/lo_LA.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 431: Password = Pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 135. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/old/lang/lt-LT.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 402: password. = Fa**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 136. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/old/lang/lt-LT.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 431: Password = Pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 137. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/old/lang/ms_MY.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 402: password. = Fa**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 138. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/old/lang/ms_MY.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 431: Password = Pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 139. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/old/lang/nl_NL.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 402: password. = Fa**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 140. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/old/lang/nl_NL.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 431: Password = Pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 141. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/old/lang/no_NO.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 402: password. = Fa**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 142. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/old/lang/no_NO.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 431: Password = Pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 143. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/old/lang/pl_PL.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 402: password. = Lo******* (9 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 144. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/old/lang/pl_PL.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 431: Password = Ha*** (5 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 145. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/old/lang/pt_BR.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 425: password. = Fa**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 146. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/old/lang/pt_BR.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 455: Password = Se*** (5 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 147. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/old/lang/pt_PT.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 455: Password = Pa******** (13 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 148. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/old/lang/ro_RO.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 403: password. = Fa**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 149. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/old/lang/ro_RO.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 432: Password = Pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 150. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/old/lang/ru_RU.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 431: Password = Па**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 151. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/old/lang/sv_SE.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 403: password. = Fa**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 152. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/old/lang/sv_SE.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 432: Password = Lö****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 153. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/old/lang/tg_PH.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 403: password. = Hi*** (5 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 154. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/old/lang/tg_PH.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 432: Password = Pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 155. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/old/lang/th_TH.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 412: password. = ล้******** (22 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 156. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/old/lang/th_TH.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 441: Password = รห****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 157. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/old/lang/tr_TR.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 404: password. = Gi*** (5 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 158. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/old/lang/tr_TR.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 433: Password = Şi*** (5 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 159. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/old/lang/uk_UA.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 431: Password = Па**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 160. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/old/lang/vi_VN.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 402: password. = Fa**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 161. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/old/lang/vi_VN.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 431: Password = Pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 162. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/old/lang/zh_CN.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 402: password. = 无法******** (12 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 163. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/ppsspp/old/lang/zh_TW.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 402: password. = 無法******** (19 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 164. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/retro/system/PPSSPP/lang/ar_AE.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 379: password. = Fa**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 165. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/retro/system/PPSSPP/lang/ar_AE.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 406: Password = Pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 166. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/retro/system/PPSSPP/lang/az_AZ.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 371: password. = Fa**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 167. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/retro/system/PPSSPP/lang/az_AZ.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 398: Password = Pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 168. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/retro/system/PPSSPP/lang/bg_BG.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 371: password. = Fa**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 169. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/retro/system/PPSSPP/lang/bg_BG.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 398: Password = Pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 170. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/retro/system/PPSSPP/lang/ca_ES.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 371: password. = Fa**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 171. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/retro/system/PPSSPP/lang/ca_ES.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 398: Password = Pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 172. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/retro/system/PPSSPP/lang/cz_CZ.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 371: password. = Fa**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 173. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/retro/system/PPSSPP/lang/cz_CZ.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 398: Password = Pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 174. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/retro/system/PPSSPP/lang/da_DK.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 371: password. = Fa**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 175. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/retro/system/PPSSPP/lang/da_DK.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 398: Password = Pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 176. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/retro/system/PPSSPP/lang/de_DE.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 371: password. = Fa**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 177. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/retro/system/PPSSPP/lang/de_DE.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 398: Password = Pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 178. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/retro/system/PPSSPP/lang/dr_ID.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 371: password. = Fa**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 179. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/retro/system/PPSSPP/lang/dr_ID.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 398: Password = Pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 180. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/retro/system/PPSSPP/lang/en_US.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 394: password. = Fa**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 181. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/retro/system/PPSSPP/lang/en_US.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 422: Password = Pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 182. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/retro/system/PPSSPP/lang/es_ES.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 371: password. = Er*** (5 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 183. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/retro/system/PPSSPP/lang/es_ES.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 398: Password = Pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 184. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/retro/system/PPSSPP/lang/es_LA.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 371: password. = Fa**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 185. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/retro/system/PPSSPP/lang/es_LA.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 398: Password = Pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 186. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/retro/system/PPSSPP/lang/fa_IR.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 371: password. = Fa**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 187. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/retro/system/PPSSPP/lang/fa_IR.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 398: Password = Pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 188. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/retro/system/PPSSPP/lang/fi_FI.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 371: password. = Fa**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 189. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/retro/system/PPSSPP/lang/fi_FI.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 398: Password = Pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 190. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/retro/system/PPSSPP/lang/fr_FR.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 371: password. = Fa**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 191. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/retro/system/PPSSPP/lang/fr_FR.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 398: Password = Pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 192. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/retro/system/PPSSPP/lang/gl_ES.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 371: password. = Fa**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 193. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/retro/system/PPSSPP/lang/gl_ES.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 398: Password = Pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 194. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/retro/system/PPSSPP/lang/gr_EL.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 371: password. = Fa**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 195. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/retro/system/PPSSPP/lang/gr_EL.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 398: Password = Pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 196. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/retro/system/PPSSPP/lang/he_IL.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 371: password. = Fa**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 197. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/retro/system/PPSSPP/lang/he_IL.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 398: Password = Pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 198. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/retro/system/PPSSPP/lang/he_IL_invert.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 371: password. = Fa**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 199. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/retro/system/PPSSPP/lang/he_IL_invert.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 398: Password = Pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 200. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/retro/system/PPSSPP/lang/hr_HR.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 371: password. = Fa**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 201. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/retro/system/PPSSPP/lang/hr_HR.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 398: Password = Pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 202. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/retro/system/PPSSPP/lang/hu_HU.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 371: password. = Fa**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 203. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/retro/system/PPSSPP/lang/hu_HU.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 398: Password = Pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 204. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/retro/system/PPSSPP/lang/id_ID.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 371: password. = Fa**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 205. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/retro/system/PPSSPP/lang/id_ID.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 398: Password = Pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 206. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/retro/system/PPSSPP/lang/it_IT.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 371: password. = Fa**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 207. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/retro/system/PPSSPP/lang/it_IT.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 398: Password = Pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 208. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/retro/system/PPSSPP/lang/ja_JP.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 371: password. = Fa**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 209. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/retro/system/PPSSPP/lang/ja_JP.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 398: Password = Pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 210. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/retro/system/PPSSPP/lang/jv_ID.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 371: password. = Fa**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 211. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/retro/system/PPSSPP/lang/jv_ID.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 398: Password = Pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 212. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/retro/system/PPSSPP/lang/ko_KR.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 370: password. = 로그** (4 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 213. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/retro/system/PPSSPP/lang/ko_KR.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 398: Password = 비밀** (4 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 214. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/retro/system/PPSSPP/lang/lo_LA.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 371: password. = Fa**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 215. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/retro/system/PPSSPP/lang/lo_LA.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 398: Password = Pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 216. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/retro/system/PPSSPP/lang/lt-LT.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 371: password. = Fa**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 217. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/retro/system/PPSSPP/lang/lt-LT.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 398: Password = Pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 218. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/retro/system/PPSSPP/lang/ms_MY.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 371: password. = Fa**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 219. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/retro/system/PPSSPP/lang/ms_MY.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 398: Password = Pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 220. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/retro/system/PPSSPP/lang/nl_NL.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 371: password. = Fa**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 221. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/retro/system/PPSSPP/lang/nl_NL.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 398: Password = Pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 222. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/retro/system/PPSSPP/lang/no_NO.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 371: password. = Fa**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 223. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/retro/system/PPSSPP/lang/no_NO.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 398: Password = Pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 224. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/retro/system/PPSSPP/lang/pl_PL.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 371: password. = Fa**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 225. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/retro/system/PPSSPP/lang/pl_PL.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 398: Password = Ha*** (5 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 226. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/retro/system/PPSSPP/lang/pt_BR.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 395: password. = Fa**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 227. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/retro/system/PPSSPP/lang/pt_BR.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 423: Password = Se*** (5 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 228. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/retro/system/PPSSPP/lang/pt_PT.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 395: password. = Fa**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 229. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/retro/system/PPSSPP/lang/pt_PT.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 422: Password = Pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 230. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/retro/system/PPSSPP/lang/ro_RO.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 372: password. = Fa**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 231. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/retro/system/PPSSPP/lang/ro_RO.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 399: Password = Pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 232. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/retro/system/PPSSPP/lang/ru_RU.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 371: password. = Fa**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 233. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/retro/system/PPSSPP/lang/ru_RU.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 398: Password = Pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 234. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/retro/system/PPSSPP/lang/sv_SE.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 372: password. = Fa**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 235. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/retro/system/PPSSPP/lang/sv_SE.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 399: Password = Lö****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 236. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/retro/system/PPSSPP/lang/tg_PH.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 371: password. = Fa**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 237. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/retro/system/PPSSPP/lang/tg_PH.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 398: Password = Pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 238. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/retro/system/PPSSPP/lang/th_TH.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 371: password. = ล้******** (22 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 239. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/retro/system/PPSSPP/lang/th_TH.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 398: Password = รห****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 240. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/retro/system/PPSSPP/lang/tr_TR.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 373: password. = Fa**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 241. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/retro/system/PPSSPP/lang/tr_TR.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 400: Password = Pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 242. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/retro/system/PPSSPP/lang/uk_UA.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 371: password. = Fa**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 243. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/retro/system/PPSSPP/lang/uk_UA.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 398: Password = Pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 244. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/retro/system/PPSSPP/lang/vi_VN.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 371: password. = Fa**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 245. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/retro/system/PPSSPP/lang/vi_VN.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 398: Password = Pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 246. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/retro/system/PPSSPP/lang/zh_CN.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 371: password. = 无法******** (12 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 247. [HIGH] Secreto en claro (password.)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/retro/system/PPSSPP/lang/zh_TW.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 371: password. = 無法******** (19 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 248. [HIGH] Secreto en claro (secretag)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/retro/system/imame4all/catver.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 1621: secretag = Pl****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 249. [HIGH] Secreto en claro (secretag)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/retro/system/imame4all/catver.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 3863: secretag = .3**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 250. [HIGH] Secreto en claro (secretab)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/retro/system/mame2003/catver.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 3577: secretab = Un******** (13 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 251. [HIGH] Secreto en claro (secretag)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/retro/system/mame2003/catver.ini`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 3578: secretag = Pl****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 252. [HIGH] Secreto en claro (secretab)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/mnt/vendor/deep/retro/system/mame2010/cheat-origin-docs-and-credits.txt`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 4084: secretab = se******** (23 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 253. [HIGH] Clave privada embebida (OPENSSH PRIVATE KEY)

- **Regla:** M3-KEY-001 · **Módulo:** M3 · **CWE:** CWE-321
- **Ruta:** `/etc/ssh/ssh_host_ecdsa_key`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

La clave privada va dentro del firmware, así que es la misma en todas las unidades y cualquiera que descargue el firmware la tiene. Si es una clave de host SSH, todas las consolas comparten identidad y se puede suplantar a cualquiera de ellas (man-in-the-middle).

**Evidencia:**

```text
-----BEGIN OPENSSH PRIVATE KEY-----
```

**Recomendación:** Eliminar la clave del firmware y generar claves únicas en el primer arranque.

### 254. [HIGH] Clave privada embebida (OPENSSH PRIVATE KEY)

- **Regla:** M3-KEY-001 · **Módulo:** M3 · **CWE:** CWE-321
- **Ruta:** `/etc/ssh/ssh_host_ed25519_key`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

La clave privada va dentro del firmware, así que es la misma en todas las unidades y cualquiera que descargue el firmware la tiene. Si es una clave de host SSH, todas las consolas comparten identidad y se puede suplantar a cualquiera de ellas (man-in-the-middle).

**Evidencia:**

```text
-----BEGIN OPENSSH PRIVATE KEY-----
```

**Recomendación:** Eliminar la clave del firmware y generar claves únicas en el primer arranque.

### 255. [HIGH] Clave privada embebida (OPENSSH PRIVATE KEY)

- **Regla:** M3-KEY-001 · **Módulo:** M3 · **CWE:** CWE-321
- **Ruta:** `/etc/ssh/ssh_host_rsa_key`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

La clave privada va dentro del firmware, así que es la misma en todas las unidades y cualquiera que descargue el firmware la tiene. Si es una clave de host SSH, todas las consolas comparten identidad y se puede suplantar a cualquiera de ellas (man-in-the-middle).

**Evidencia:**

```text
-----BEGIN OPENSSH PRIVATE KEY-----
```

**Recomendación:** Eliminar la clave del firmware y generar claves únicas en el primer arranque.

### 256. [HIGH] Clave privada embebida (DSA PRIVATE KEY, EC PRIVATE KEY, PRIVATE KEY, RSA PRIVATE KEY)

- **Regla:** M3-KEY-001 · **Módulo:** M3 · **CWE:** CWE-321
- **Ruta:** `/usr/lib/aarch64-linux-gnu/libgnutls.so.30.31.0`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

La clave privada va dentro del firmware, así que es la misma en todas las unidades y cualquiera que descargue el firmware la tiene.

**Evidencia:**

```text
-----BEGIN DSA PRIVATE KEY----- / -----BEGIN EC PRIVATE KEY----- / -----BEGIN PRIVATE KEY----- / -----BEGIN RSA PRIVATE KEY-----
```

**Recomendación:** Eliminar la clave del firmware y generar claves únicas en el primer arranque.

### 257. [HIGH] Actualización instalada sin verificar la firma

- **Regla:** M3-OTA-001 · **Módulo:** M3 · **CWE:** CWE-494, CWE-319, CWE-295
- **Ruta:** `/mnt/mod/update/mod/main.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

El script escribe el firmware o el sistema y no verifica ninguna firma. Quien pueda colocar un paquete (tarjeta SD, descarga) consigue ejecutar código como root.

**Evidencia:**

```text
línea 49: zip_ref.extractall("/")
```

**Recomendación:** Firmar los paquetes de actualización y verificar la firma en el dispositivo antes de instalar (p. ej. swupdate con -k, RAUC o openssl dgst -verify).

### 258. [HIGH] Actualización instalada sin verificar la firma

- **Regla:** M3-OTA-001 · **Módulo:** M3 · **CWE:** CWE-494, CWE-319, CWE-295
- **Ruta:** `/mnt/mod/update/mod/update.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

El script escribe el firmware o el sistema y no verifica ninguna firma. Quien pueda colocar un paquete (tarjeta SD, descarga) consigue ejecutar código como root.

**Evidencia:**

```text
línea 400: ("mnt.dep", "/"),
```

**Recomendación:** Firmar los paquetes de actualización y verificar la firma en el dispositivo antes de instalar (p. ej. swupdate con -k, RAUC o openssl dgst -verify).

### 259. [HIGH] Directorio escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/etc/chatscripts`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
drwxrwsrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 260. [HIGH] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/etc/chatscripts/gprs`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 261. [HIGH] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/etc/chatscripts/pap`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 262. [HIGH] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/etc/chatscripts/provider`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 263. [HIGH] Directorio escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/etc/polkit-1/localauthority`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
drwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 264. [HIGH] Directorio escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/etc/polkit-1/localauthority/10-vendor.d`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
drwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 265. [HIGH] Directorio escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/etc/polkit-1/localauthority/20-org.d`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
drwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 266. [HIGH] Directorio escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/etc/polkit-1/localauthority/30-site.d`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
drwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 267. [HIGH] Directorio escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/etc/polkit-1/localauthority/50-local.d`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
drwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 268. [HIGH] Directorio escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/etc/polkit-1/localauthority/90-mandatory.d`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
drwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 269. [HIGH] Directorio escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/etc/ppp/peers`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
drwxrwsrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 270. [HIGH] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/etc/ppp/peers/provider`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 271. [HIGH] Directorio escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/etc/ssl/private`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
drwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 272. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/ctrl/RA_launch.sh`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 273. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/ctrl/autocore.sh`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 274. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/ctrl/bezels.sh`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 275. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/ctrl/pwr_new.sh`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 276. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/ctrl/random.sh`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 277. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/ctrl/shaders.sh`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 278. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/graphic.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 279. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/input.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 280. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/language.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 281. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/main.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 282. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/update.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 283. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/update.sh`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 284. [HIGH] Directorio escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/root`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
drwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 285. [HIGH] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/root/.bash_history`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 286. [HIGH] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/root/.bashrc`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 287. [HIGH] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/root/.profile`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 288. [HIGH] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/root/.viminfo`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 289. [HIGH] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/usr/bin/evtest`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 290. [HIGH] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/usr/bin/mpv`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 291. [HIGH] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/usr/bin/unzip`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 292. [HIGH] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/usr/bin/zip`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 293. [HIGH] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/usr/lib/aarch64-linux-gnu/libjpeg.so.62`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 294. [HIGH] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/usr/lib/libass.so.9`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 295. [HIGH] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/usr/lib/libavcodec.so.58`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 296. [HIGH] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/usr/lib/libavdevice.so.58`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 297. [HIGH] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/usr/lib/libavfilter.so.7`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 298. [HIGH] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/usr/lib/libavformat.so.58`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 299. [HIGH] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/usr/lib/libavutil.so.56`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 300. [HIGH] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/usr/lib/libcrypto.so.1.1`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 301. [HIGH] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/usr/lib/libdav1d.so.6`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 302. [HIGH] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/usr/lib/libluajit-5.1.so.2`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 303. [HIGH] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/usr/lib/libspeex.so.1`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 304. [HIGH] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/usr/lib/libssl.so.1.1`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 305. [HIGH] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/usr/lib/libswresample.so.3`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 306. [HIGH] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/usr/lib/libswscale.so.5`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 307. [HIGH] Directorio escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/usr/lib/modules`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
drwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 308. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/bin/video/FFplay.sh`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 309. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/ctrl/cpu_setting.sh`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 310. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/ctrl/forceOS.sh`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 311. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/ctrl/loadapp.sh`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 312. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/ctrl/mmc.sh`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 313. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/ctrl/mmc_new.sh`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 314. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/ctrl/moto.sh`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 315. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/ctrl/ntpd.sh`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 316. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/ctrl/pwr_new.sh`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 317. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/ctrl/setBluetooth.sh`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 318. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/ctrl/setMusic.sh`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 319. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/ctrl/setNDS.sh`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 320. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/ctrl/setPSP.sh`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 321. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/ctrl/setRA.sh`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 322. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/ctrl/udisk.sh`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 323. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/drastic-modify/launch.sh`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=65534 gid=65534
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 324. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/emuJava/jdk/lib/libaudio.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=65534
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 325. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/emuJava/jdk/lib/libawt.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=65534
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 326. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/emuJava/jdk/lib/libawt_headless.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=65534
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 327. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/emuJava/jdk/lib/libdt_socket.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=65534
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 328. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/emuJava/jdk/lib/libextnet.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=65534
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 329. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/emuJava/jdk/lib/libfontmanager.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=65534
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 330. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/emuJava/jdk/lib/libfreetype.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=65534
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 331. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/emuJava/jdk/lib/libinstrument.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=65534
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 332. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/emuJava/jdk/lib/libj2gss.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=65534
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 333. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/emuJava/jdk/lib/libj2pcsc.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=65534
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 334. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/emuJava/jdk/lib/libj2pkcs11.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=65534
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 335. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/emuJava/jdk/lib/libjaas.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=65534
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 336. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/emuJava/jdk/lib/libjava.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=65534
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 337. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/emuJava/jdk/lib/libjavajpeg.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=65534
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 338. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/emuJava/jdk/lib/libjdwp.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=65534
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 339. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/emuJava/jdk/lib/libjimage.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=65534
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 340. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/emuJava/jdk/lib/libjli.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=65534
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 341. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/emuJava/jdk/lib/libjsig.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=65534
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 342. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/emuJava/jdk/lib/libjsound.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=65534
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 343. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/emuJava/jdk/lib/liblcms.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=65534
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 344. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/emuJava/jdk/lib/liblwjgl.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=65534
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 345. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/emuJava/jdk/lib/liblwjgl_opengles.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=65534
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 346. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/emuJava/jdk/lib/libm3g.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=65534
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 347. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/emuJava/jdk/lib/libmanagement.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=65534
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 348. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/emuJava/jdk/lib/libmanagement_agent.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=65534
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 349. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/emuJava/jdk/lib/libmanagement_ext.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=65534
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 350. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/emuJava/jdk/lib/libmicro3d.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=65534
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 351. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/emuJava/jdk/lib/libmlib_image.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=65534
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 352. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/emuJava/jdk/lib/libnet.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=65534
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 353. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/emuJava/jdk/lib/libnio.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=65534
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 354. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/emuJava/jdk/lib/libprefs.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=65534
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 355. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/emuJava/jdk/lib/librmi.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=65534
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 356. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/emuJava/jdk/lib/libsctp.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=65534
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 357. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/emuJava/jdk/lib/libsyslookup.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=65534
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 358. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/emuJava/jdk/lib/libverify.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=65534
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 359. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/emuJava/jdk/lib/libzip.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=65534
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 360. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/emuJava/jdk/lib/server/libjsig.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=65534
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 361. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/emuJava/jdk/lib/server/libjvm.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=65534
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 362. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/emuJava/launch.sh`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=65534 gid=65534
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 363. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/openBOR/scripts/openbor.sh`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 364. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/retro/assets/xmb/NPMApng2PMApng.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 365. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/retro/assets/xmb/convert.sh`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 366. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/retro/cores/2048_libretro.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 367. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/retro/cores/3dengine_libretro.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 368. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/retro/cores/a5200_libretro.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 369. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/retro/cores/atari800_libretro.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 370. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/retro/cores/bluemsx_libretro.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 371. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/retro/cores/cannonball_libretro.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 372. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/retro/cores/dinothawr_libretro.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 373. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/retro/cores/dosbox_pure_libretro.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 374. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/retro/cores/easyrpg_libretro.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 375. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/retro/cores/ecwolf_libretro.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 376. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/retro/cores/fake08_libretro.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 377. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/retro/cores/fbalpha2012_G_libretro.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 378. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/retro/cores/fbalpha2012_cps1_libretro.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 379. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/retro/cores/fbalpha2012_cps2_libretro.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 380. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/retro/cores/fbalpha2012_cps3_libretro.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 381. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/retro/cores/fbalpha2012_libretro.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 382. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/retro/cores/fbalpha2012_neogeo_libretro.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 383. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/retro/cores/fbalpha2016_libretro.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 384. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/retro/cores/fbalpha2018_libretro.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 385. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/retro/cores/fbalpha_libretro.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 386. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/retro/cores/fbneo_G_libretro.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 387. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/retro/cores/fbneo_libretro.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 388. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/retro/cores/fceumm_libretro.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 389. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/retro/cores/flycast_libretro.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 390. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/retro/cores/flycast_xtreme_libretro.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 391. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/retro/cores/gambatte_libretro.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 392. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/retro/cores/gearboy_libretro.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 393. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/retro/cores/genesis_plus_gx_libretro.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 394. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/retro/cores/gpsp_libretro.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 395. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/retro/cores/gw_libretro.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 396. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/retro/cores/handy_libretro.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 397. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/retro/cores/hatari_libretro.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 398. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/retro/cores/mame2000_libretro.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 399. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/retro/cores/mame2003_plus_G_libretro.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 400. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/retro/cores/mame2003_plus_libretro.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 401. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/retro/cores/mame2003_xtreme_libretro.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 402. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/retro/cores/mame2010_libretro.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 403. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/retro/cores/mame2022xtreme_libretro.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 404. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/retro/cores/mednafen_ngp_libretro.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 405. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/retro/cores/mednafen_pce_fast_libretro.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 406. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/retro/cores/mednafen_vb_libretro.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 407. [HIGH] Script o biblioteca escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/vendor/deep/retro/cores/mednafen_wswan_libretro.so`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

Cualquier usuario o proceso puede modificarlo. Eso permite sustituir binarios, scripts o configuración que ejecuta otro usuario, a menudo root.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 408. [MEDIUM] El actualizador deja ficheros escribibles por todos (777)

- **Regla:** M3-OTA-001 · **Módulo:** M3 · **CWE:** CWE-494, CWE-319, CWE-295
- **Ruta:** `/mnt/mod/update/mod/update.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

El proceso de actualización aplica permisos 777: cualquier usuario puede modificar después lo instalado, y si son scripts o binarios que ejecuta root, escalar privilegios.

**Evidencia:**

```text
línea 293: full_path.chmod(0o777) (y 4 más)
```

**Recomendación:** Instalar con permisos mínimos (0755 para ejecutables, 0644 para el resto).

### 409. [MEDIUM] El actualizador desactiva las actualizaciones de seguridad

- **Regla:** M3-OTA-001 · **Módulo:** M3 · **CWE:** CWE-494, CWE-319, CWE-295
- **Ruta:** `/mnt/mod/update/mod/update.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

Desinstala o desactiva unattended-upgrades: el sistema deja de recibir los parches de seguridad de la distribución.

**Evidencia:**

```text
línea 445: futures.append(executor.submit(subprocess.run, ["apt", "-y", "remove", "unattended-upgrades"],
```

**Recomendación:** No desactivar las actualizaciones de seguridad o proporcionarlas por otra vía.

### 410. [MEDIUM] Binario setuid: ssh-keysign

- **Regla:** M3-PERM-001 · **Módulo:** M3 · **CWE:** CWE-250
- **Ruta:** `/usr/lib/openssh/ssh-keysign`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

ssh-keysign se ejecuta con los privilegios de su propietario (setuid).

**Evidencia:**

```text
-rwsr-xr-x uid=0 gid=0
```

**Recomendación:** Quitar el bit (chmod u-s / g-s) salvo que sea imprescindible; en BusyBox, usar FEATURE_SUID con busybox.conf o binarios separados.

### 411. [MEDIUM] Binario setuid: snap-confine

- **Regla:** M3-PERM-001 · **Módulo:** M3 · **CWE:** CWE-250
- **Ruta:** `/usr/lib/snapd/snap-confine`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

snap-confine se ejecuta con los privilegios de su propietario (setuid).

**Evidencia:**

```text
-rwsr-xr-x uid=0 gid=0
```

**Recomendación:** Quitar el bit (chmod u-s / g-s) salvo que sea imprescindible; en BusyBox, usar FEATURE_SUID con busybox.conf o binarios separados.

### 412. [MEDIUM] Directorio escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/emuelec`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
drwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 413. [MEDIUM] Directorio escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/emuelec/configs`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
drwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 414. [MEDIUM] Directorio escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/emuelec/configs/gptokeyb`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
drwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 415. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/emuelec/configs/gptokeyb/default.gptk`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 416. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/emuelec/configs/gptokeyb/solarus-run.gptk`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 417. [MEDIUM] Directorio escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/emuelec/saturn`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
drwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 418. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/emuelec/saturn/input.cfg`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=65534 gid=65534
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 419. [MEDIUM] Directorio escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
drwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 420. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/ctrl/apps`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 421. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/ctrl/autostart`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 422. [MEDIUM] Directorio escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/ctrl/configs`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
drwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 423. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/ctrl/joy`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 424. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/ctrl/joyguid`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 425. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/ctrl/lastgame`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 426. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/ctrl/load`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 427. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/ctrl/ndscheat`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 428. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/ctrl/printstr`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 429. [MEDIUM] Directorio escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/ctrl/res`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
drwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 430. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/ctrl/spy`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 431. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/ctrl/sw`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 432. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/ctrl/tips`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 433. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/ctrl/unzip`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 434. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/ctrl/volumeCtrl.dge`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 435. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/ctrl/zip`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 436. [MEDIUM] Directorio escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
drwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 437. [MEDIUM] Directorio escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/__pycache__`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
drwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 438. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/__pycache__/graphic.cpython-310.pyc`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 439. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/__pycache__/input.cpython-310.pyc`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 440. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/__pycache__/language.cpython-310.pyc`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 441. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/__pycache__/main.cpython-310.pyc`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 442. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/__pycache__/update.cpython-310.pyc`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 443. [MEDIUM] Directorio escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/data`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
drwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 444. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/data/35.dep`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 445. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/data/Roms.dep`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 446. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/data/apps.dep`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 447. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/data/hdmi.dep`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 448. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/data/mnt.dep`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 449. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/data/psp.dep`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 450. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/data/shader.dep`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 451. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/data/usr.dep`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 452. [MEDIUM] Directorio escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/lang`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
drwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 453. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/lang/de_DE.json`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 454. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/lang/en_US.json`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 455. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/lang/es_LA.json`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 456. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/lang/fr_FR.json`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 457. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/lang/ja_JP.json`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 458. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/lang/ko_KR.json`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 459. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/lang/pt_BR.json`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 460. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/lang/ru_RU.json`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 461. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/lang/zh_CN.json`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 462. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/lang/zh_TW.json`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 463. [MEDIUM] Servicio remoto en el arranque: sshd

- **Regla:** M3-SVC-001 · **Módulo:** M3 · **CWE:** CWE-1188, CWE-319
- **Ruta:** `/etc/init.d/ssh`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

Servidor SSH expuesto: el riesgo depende de las credenciales y claves de host.

**Evidencia:**

```text
línea 16: test -x /usr/sbin/sshd || exit 0
```

**Recomendación:** Desactivar el servicio por defecto o dejar que el usuario lo active, con credenciales propias de cada dispositivo.

### 464. [MEDIUM] Servicio remoto habilitado en systemd: ssh.service

- **Regla:** M3-SVC-001 · **Módulo:** M3 · **CWE:** CWE-1188, CWE-319
- **Ruta:** `/etc/systemd/system/multi-user.target.wants/ssh.service`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

Servidor SSH expuesto: el riesgo depende de las credenciales y claves de host.

**Evidencia:**

```text
/etc/systemd/system/multi-user.target.wants/ssh.service -> /lib/systemd/system/ssh.service
```

**Recomendación:** Deshabilitar la unidad (systemctl disable) en la imagen de fábrica.

### 465. [LOW] Clave privada embebida (RSA PRIVATE KEY)

- **Regla:** M3-KEY-001 · **Módulo:** M3 · **CWE:** CWE-321
- **Ruta:** `/usr/lib/python3/dist-packages/Cryptodome/SelfTest/Cipher/test_pkcs1_15.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

La clave privada va dentro del firmware, así que es la misma en todas las unidades y cualquiera que descargue el firmware la tiene. La ruta sugiere que es una clave de ejemplo o de tests.

**Evidencia:**

```text
-----BEGIN RSA PRIVATE KEY-----
```

**Recomendación:** Eliminar la clave del firmware y generar claves únicas en el primer arranque.

### 466. [LOW] Clave privada embebida (DSA PRIVATE KEY, ENCRYPTED PRIVATE KEY, PRIVATE KEY)

- **Regla:** M3-KEY-001 · **Módulo:** M3 · **CWE:** CWE-321
- **Ruta:** `/usr/lib/python3/dist-packages/Cryptodome/SelfTest/PublicKey/test_import_DSA.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

La clave privada va dentro del firmware, así que es la misma en todas las unidades y cualquiera que descargue el firmware la tiene. La clave está cifrada; el riesgo depende de la robustez de la contraseña. La ruta sugiere que es una clave de ejemplo o de tests.

**Evidencia:**

```text
-----BEGIN DSA PRIVATE KEY----- / -----BEGIN ENCRYPTED PRIVATE KEY----- / -----BEGIN PRIVATE KEY-----
```

**Recomendación:** Eliminar la clave del firmware y generar claves únicas en el primer arranque.

### 467. [LOW] Clave privada embebida (EC PRIVATE KEY)

- **Regla:** M3-KEY-001 · **Módulo:** M3 · **CWE:** CWE-321
- **Ruta:** `/usr/lib/python3/dist-packages/Cryptodome/SelfTest/PublicKey/test_import_ECC.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

La clave privada va dentro del firmware, así que es la misma en todas las unidades y cualquiera que descargue el firmware la tiene. La ruta sugiere que es una clave de ejemplo o de tests.

**Evidencia:**

```text
-----BEGIN EC PRIVATE KEY-----
```

**Recomendación:** Eliminar la clave del firmware y generar claves únicas en el primer arranque.

### 468. [LOW] Clave privada embebida (ENCRYPTED PRIVATE KEY, PRIVATE KEY, RSA PRIVATE KEY)

- **Regla:** M3-KEY-001 · **Módulo:** M3 · **CWE:** CWE-321
- **Ruta:** `/usr/lib/python3/dist-packages/Cryptodome/SelfTest/PublicKey/test_import_RSA.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

La clave privada va dentro del firmware, así que es la misma en todas las unidades y cualquiera que descargue el firmware la tiene. La clave está cifrada; el riesgo depende de la robustez de la contraseña. La ruta sugiere que es una clave de ejemplo o de tests.

**Evidencia:**

```text
-----BEGIN ENCRYPTED PRIVATE KEY----- / -----BEGIN PRIVATE KEY----- / -----BEGIN RSA PRIVATE KEY-----
```

**Recomendación:** Eliminar la clave del firmware y generar claves únicas en el primer arranque.

### 469. [LOW] Clave privada embebida (PRIVATE KEY)

- **Regla:** M3-KEY-001 · **Módulo:** M3 · **CWE:** CWE-321
- **Ruta:** `/usr/share/doc/libio-socket-ssl-perl/examples/simulate_proxy.pl`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

La clave privada va dentro del firmware, así que es la misma en todas las unidades y cualquiera que descargue el firmware la tiene. La ruta sugiere que es una clave de ejemplo o de tests.

**Evidencia:**

```text
-----BEGIN PRIVATE KEY-----
```

**Recomendación:** Eliminar la clave del firmware y generar claves únicas en el primer arranque.

### 470. [LOW] Clave privada embebida (RSA PRIVATE KEY)

- **Regla:** M3-KEY-001 · **Módulo:** M3 · **CWE:** CWE-321
- **Ruta:** `/usr/share/doc/libnet-ssleay-perl/examples/server_key.pem`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

La clave privada va dentro del firmware, así que es la misma en todas las unidades y cualquiera que descargue el firmware la tiene. La clave está cifrada; el riesgo depende de la robustez de la contraseña. La ruta sugiere que es una clave de ejemplo o de tests.

**Evidencia:**

```text
-----BEGIN RSA PRIVATE KEY-----
```

**Recomendación:** Eliminar la clave del firmware y generar claves únicas en el primer arranque.

### 471. [LOW] Binario setuid: fusermount3

- **Regla:** M3-PERM-001 · **Módulo:** M3 · **CWE:** CWE-250
- **Ruta:** `/usr/bin/fusermount3`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

fusermount3 se ejecuta con los privilegios de su propietario (setuid).

**Evidencia:**

```text
-rwsr-xr-x uid=0 gid=0
```

**Recomendación:** Quitar el bit (chmod u-s / g-s) salvo que sea imprescindible; en BusyBox, usar FEATURE_SUID con busybox.conf o binarios separados.

### 472. [LOW] Binario setgid: ssh-agent

- **Regla:** M3-PERM-001 · **Módulo:** M3 · **CWE:** CWE-250
- **Ruta:** `/usr/bin/ssh-agent`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

ssh-agent se ejecuta con los privilegios de su propietario (setgid).

**Evidencia:**

```text
-rwxr-sr-x uid=0 gid=112
```

**Recomendación:** Quitar el bit (chmod u-s / g-s) salvo que sea imprescindible; en BusyBox, usar FEATURE_SUID con busybox.conf o binarios separados.

### 473. [LOW] Binario setgid: write.ul

- **Regla:** M3-PERM-001 · **Módulo:** M3 · **CWE:** CWE-250
- **Ruta:** `/usr/bin/write.ul`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

write.ul se ejecuta con los privilegios de su propietario (setgid).

**Evidencia:**

```text
-rwxr-sr-x uid=0 gid=0
```

**Recomendación:** Quitar el bit (chmod u-s / g-s) salvo que sea imprescindible; en BusyBox, usar FEATURE_SUID con busybox.conf o binarios separados.

### 474. [INFO] Más rutas escribibles por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p5-rootfs`

**Evidencia:**

```text
179 rutas más no se muestran (límite 100); ver metadata-N.json
```

### 475. [INFO] Más rutas escribibles por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-26-2135-rg35xx-plus-stock/extracted/p6-appfs`

**Evidencia:**

```text
32901 rutas más no se muestran (límite 100); ver metadata-N.json
```
