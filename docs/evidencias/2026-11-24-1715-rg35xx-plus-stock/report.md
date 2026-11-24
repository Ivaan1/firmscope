# Informe FirmScope

Generado: 2026-11-24T16:21:26+00:00 · FirmScope 0.1.0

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

- `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`
  - Metadatos leídos con debugfs de `/home/ivan/firmware/rg35xx_sd.img (offset 0x89400000)`
  - 93315 entradas, 14623 enlaces simbólicos

## Resumen

| Severidad | Hallazgos |
|---|---|
| critical | 0 |
| high | 1164 |
| medium | 96 |
| low | 5 |
| info | 1 |
| **total** | **1266** |

## Hallazgos

| # | Severidad | Regla | Módulo | Ruta | Título |
|---|---|---|---|---|---|
| 1 | high | M3-CRED-002 | M3 | `/etc/hostapd/hostapd.conf` | Secreto en claro (wpa_passphrase) |
| 2 | high | M3-CRED-002 | M3 | `/etc/ssl/openssl.cnf` | Secreto en claro (secret) |
| 3 | high | M3-CRED-002 | M3 | `/usr/lib/aarch64-linux-gnu/gobject-introspection/giscanner/ccompiler.py` | Secreto en claro (line_tokens) |
| 4 | high | M3-CRED-002 | M3 | `/usr/lib/aarch64-linux-gnu/gobject-introspection/giscanner/docwriter.py` | Secreto en claro (tokens) |
| 5 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/cgi.py` | Secreto en claro (pwd) |
| 6 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/cgitb.py` | Secreto en claro (tokenize.NEWLINE) |
| 7 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/cgitb.py` | Secreto en claro (lasttoken) |
| 8 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/distutils/command/register.py` | Secreto en claro (self.password) |
| 9 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/distutils/command/register.py` | Secreto en claro (password) |
| 10 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/distutils/command/register.py` | Secreto en claro (password) |
| 11 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/distutils/command/register.py` | Secreto en claro (password) |
| 12 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/distutils/command/register.py` | Secreto en claro (self.distribution.password) |
| 13 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/distutils/command/register.py` | Secreto en claro (password_mgr) |
| 14 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/distutils/command/upload.py` | Secreto en claro (self.password) |
| 15 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/distutils/command/upload.py` | Secreto en claro (self.password) |
| 16 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/distutils/config.py` | Secreto en claro (password) |
| 17 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/email/_header_value_parser.py` | Secreto en claro (TOKEN_ENDS) |
| 18 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/email/_header_value_parser.py` | Secreto en claro (token_type) |
| 19 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/email/_header_value_parser.py` | Secreto en claro (token_type) |
| 20 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/email/_header_value_parser.py` | Secreto en claro (token_type) |
| 21 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/email/_header_value_parser.py` | Secreto en claro (token_type) |
| 22 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/email/_header_value_parser.py` | Secreto en claro (token_type) |
| 23 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/email/_header_value_parser.py` | Secreto en claro (token_type) |
| 24 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/email/_header_value_parser.py` | Secreto en claro (token_type) |
| 25 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/email/_header_value_parser.py` | Secreto en claro (token_type) |
| 26 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/email/_header_value_parser.py` | Secreto en claro (token_type) |
| 27 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/email/generator.py` | Secreto en claro (token) |
| 28 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/ftplib.py` | Secreto en claro (passwd) |
| 29 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/ftplib.py` | Secreto en claro (passwd) |
| 30 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/ftplib.py` | Secreto en claro (passwd) |
| 31 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/functools.py` | Secreto en claro (cache_token) |
| 32 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/gettext.py` | Secreto en claro (_token_pattern) |
| 33 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/hashlib.py` | Secreto en claro (password) |
| 34 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/http/cookiejar.py` | Secreto en claro (HEADER_TOKEN_RE) |
| 35 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/http/cookiejar.py` | Secreto en claro (token) |
| 36 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/imaplib.py` | Secreto en claro (self.password) |
| 37 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/imaplib.py` | Secreto en claro (PASSWD) |
| 38 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/inspect.py` | Secreto en claro (tokens) |
| 39 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/inspect.py` | Secreto en claro (token_stream) |
| 40 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/inspect.py` | Secreto en claro (ERRORTOKEN) |
| 41 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/lib2to3/btm_matcher.py` | Secreto en claro (node_token) |
| 42 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/lib2to3/btm_matcher.py` | Secreto en claro (node_token) |
| 43 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/lib2to3/btm_utils.py` | Secreto en claro (tokens) |
| 44 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/lib2to3/btm_utils.py` | Secreto en claro (token_labels) |
| 45 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/lib2to3/patcomp.py` | Secreto en claro (tokens) |
| 46 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/lib2to3/patcomp.py` | Secreto en claro (TOKEN) |
| 47 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/lib2to3/pgen2/driver.py` | Secreto en claro (tokens) |
| 48 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/lib2to3/pgen2/driver.py` | Secreto en claro (tokens) |
| 49 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/lib2to3/pgen2/pgen.py` | Secreto en claro (itoken) |
| 50 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/lib2to3/pgen2/tokenize.py` | Secreto en claro (tokeneater) |
| 51 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/lib2to3/pgen2/tokenize.py` | Secreto en claro (Token) |
| 52 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/lib2to3/pgen2/tokenize.py` | Secreto en claro (PseudoToken) |
| 53 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/lib2to3/pgen2/tokenize.py` | Secreto en claro (tokeneater) |
| 54 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/lib2to3/pgen2/tokenize.py` | Secreto en claro (comment_token) |
| 55 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/lib2to3/pgen2/tokenize.py` | Secreto en claro (token) |
| 56 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/lib2to3/refactor.py` | Secreto en claro (tokens) |
| 57 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/logging/handlers.py` | Secreto en claro (self.password) |
| 58 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/multiprocessing/connection.py` | Secreto en claro (authkey) |
| 59 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/multiprocessing/connection.py` | Secreto en claro (self._authkey) |
| 60 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/multiprocessing/connection.py` | Secreto en claro (authkey) |
| 61 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/multiprocessing/managers.py` | Secreto en claro (self.authkey) |
| 62 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/multiprocessing/managers.py` | Secreto en claro (authkey) |
| 63 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/multiprocessing/managers.py` | Secreto en claro (self._authkey) |
| 64 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/multiprocessing/managers.py` | Secreto en claro (authkey) |
| 65 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/multiprocessing/managers.py` | Secreto en claro (authkey) |
| 66 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/multiprocessing/managers.py` | Secreto en claro (authkey) |
| 67 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/multiprocessing/managers.py` | Secreto en claro (authkey) |
| 68 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/multiprocessing/managers.py` | Secreto en claro (authkey) |
| 69 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/multiprocessing/managers.py` | Secreto en claro (authkey) |
| 70 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/multiprocessing/managers.py` | Secreto en claro (authkey) |
| 71 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/multiprocessing/resource_sharer.py` | Secreto en claro (authkey) |
| 72 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/multiprocessing/resource_sharer.py` | Secreto en claro (authkey) |
| 73 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/multiprocessing/resource_sharer.py` | Secreto en claro (authkey) |
| 74 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/multiprocessing/spawn.py` | Secreto en claro (authkey) |
| 75 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/multiprocessing/spawn.py` | Secreto en claro (.authkey) |
| 76 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/netrc.py` | Secreto en claro (password) |
| 77 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/nntplib.py` | Secreto en claro (tokens) |
| 78 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/nntplib.py` | Secreto en claro (token) |
| 79 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/nntplib.py` | Secreto en claro (password) |
| 80 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/nntplib.py` | Secreto en claro (tokens) |
| 81 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/nntplib.py` | Secreto en claro (password) |
| 82 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/plistlib.py` | Secreto en claro (token) |
| 83 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/plistlib.py` | Secreto en claro (tokenL) |
| 84 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/shlex.py` | Secreto en claro (self.token) |
| 85 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/shlex.py` | Secreto en claro (self.token) |
| 86 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/shlex.py` | Secreto en claro (self.token) |
| 87 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/shlex.py` | Secreto en claro (self.token) |
| 88 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/shlex.py` | Secreto en claro (self.token) |
| 89 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/shlex.py` | Secreto en claro (token) |
| 90 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/smtplib.py` | Secreto en claro (self.password) |
| 91 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/test/support/__init__.py` | Secreto en claro (tokens) |
| 92 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/test/test_support.py` | Secreto en claro (cls._warnings_helper_token) |
| 93 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/test/test_support.py` | Secreto en claro (cls._test_support_token) |
| 94 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/tokenize.py` | Secreto en claro (Token) |
| 95 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/tokenize.py` | Secreto en claro (PseudoToken) |
| 96 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/tokenize.py` | Secreto en claro (comment_token) |
| 97 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/tokenize.py` | Secreto en claro (token) |
| 98 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/tokenize.py` | Secreto en claro (token_type) |
| 99 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/tokenize.py` | Secreto en claro (token_type) |
| 100 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/urllib/parse.py` | Secreto en claro (password) |
| 101 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/urllib/parse.py` | Secreto en claro (password) |
| 102 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/urllib/parse.py` | Secreto en claro (passwd) |
| 103 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/urllib/request.py` | Secreto en claro (passwd) |
| 104 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/urllib/request.py` | Secreto en claro (password) |
| 105 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/urllib/request.py` | Secreto en claro (password_mgr) |
| 106 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/urllib/request.py` | Secreto en claro (self.passwd) |
| 107 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/urllib/request.py` | Secreto en claro (self.add_password) |
| 108 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/urllib/request.py` | Secreto en claro (passwd) |
| 109 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/urllib/request.py` | Secreto en claro (passwd) |
| 110 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/urllib/request.py` | Secreto en claro (self.passwd) |
| 111 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/urllib/request.py` | Secreto en claro (self.add_password) |
| 112 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/urllib/request.py` | Secreto en claro (passwd) |
| 113 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/xml/dom/expatbuilder.py` | Secreto en claro (NMTOKEN) |
| 114 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/xml/dom/expatbuilder.py` | Secreto en claro (NMTOKENS) |
| 115 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/xml/etree/ElementPath.py` | Secreto en claro (xpath_tokenizer_re) |
| 116 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/zipfile.py` | Secreto en claro (pwd) |
| 117 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/zipfile.py` | Secreto en claro (pwd) |
| 118 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/zipfile.py` | Secreto en claro (pwd) |
| 119 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/zipfile.py` | Secreto en claro (pwd) |
| 120 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/zipfile.py` | Secreto en claro (pwd) |
| 121 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/zipfile.py` | Secreto en claro (pwd) |
| 122 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/zipfile.py` | Secreto en claro (pwd) |
| 123 | high | M3-CRED-002 | M3 | `/usr/lib/python3.10/zipfile.py` | Secreto en claro (pwd) |
| 124 | high | M3-CRED-002 | M3 | `/usr/lib/python3.11/distutils/command/register.py` | Secreto en claro (self.password) |
| 125 | high | M3-CRED-002 | M3 | `/usr/lib/python3.11/distutils/command/register.py` | Secreto en claro (password) |
| 126 | high | M3-CRED-002 | M3 | `/usr/lib/python3.11/distutils/command/register.py` | Secreto en claro (password) |
| 127 | high | M3-CRED-002 | M3 | `/usr/lib/python3.11/distutils/command/register.py` | Secreto en claro (password) |
| 128 | high | M3-CRED-002 | M3 | `/usr/lib/python3.11/distutils/command/register.py` | Secreto en claro (self.distribution.password) |
| 129 | high | M3-CRED-002 | M3 | `/usr/lib/python3.11/distutils/command/register.py` | Secreto en claro (password_mgr) |
| 130 | high | M3-CRED-002 | M3 | `/usr/lib/python3.11/distutils/command/upload.py` | Secreto en claro (self.password) |
| 131 | high | M3-CRED-002 | M3 | `/usr/lib/python3.11/distutils/command/upload.py` | Secreto en claro (self.password) |
| 132 | high | M3-CRED-002 | M3 | `/usr/lib/python3.11/distutils/config.py` | Secreto en claro (password) |
| 133 | high | M3-CRED-002 | M3 | `/usr/lib/python3.11/lib2to3/btm_matcher.py` | Secreto en claro (node_token) |
| 134 | high | M3-CRED-002 | M3 | `/usr/lib/python3.11/lib2to3/btm_matcher.py` | Secreto en claro (node_token) |
| 135 | high | M3-CRED-002 | M3 | `/usr/lib/python3.11/lib2to3/btm_utils.py` | Secreto en claro (tokens) |
| 136 | high | M3-CRED-002 | M3 | `/usr/lib/python3.11/lib2to3/btm_utils.py` | Secreto en claro (token_labels) |
| 137 | high | M3-CRED-002 | M3 | `/usr/lib/python3.11/lib2to3/patcomp.py` | Secreto en claro (tokens) |
| 138 | high | M3-CRED-002 | M3 | `/usr/lib/python3.11/lib2to3/patcomp.py` | Secreto en claro (TOKEN) |
| 139 | high | M3-CRED-002 | M3 | `/usr/lib/python3.11/lib2to3/pgen2/driver.py` | Secreto en claro (tokens) |
| 140 | high | M3-CRED-002 | M3 | `/usr/lib/python3.11/lib2to3/pgen2/driver.py` | Secreto en claro (tokens) |
| 141 | high | M3-CRED-002 | M3 | `/usr/lib/python3.11/lib2to3/pgen2/pgen.py` | Secreto en claro (itoken) |
| 142 | high | M3-CRED-002 | M3 | `/usr/lib/python3.11/lib2to3/pgen2/tokenize.py` | Secreto en claro (tokeneater) |
| 143 | high | M3-CRED-002 | M3 | `/usr/lib/python3.11/lib2to3/pgen2/tokenize.py` | Secreto en claro (Token) |
| 144 | high | M3-CRED-002 | M3 | `/usr/lib/python3.11/lib2to3/pgen2/tokenize.py` | Secreto en claro (PseudoToken) |
| 145 | high | M3-CRED-002 | M3 | `/usr/lib/python3.11/lib2to3/pgen2/tokenize.py` | Secreto en claro (tokeneater) |
| 146 | high | M3-CRED-002 | M3 | `/usr/lib/python3.11/lib2to3/pgen2/tokenize.py` | Secreto en claro (comment_token) |
| 147 | high | M3-CRED-002 | M3 | `/usr/lib/python3.11/lib2to3/pgen2/tokenize.py` | Secreto en claro (token) |
| 148 | high | M3-CRED-002 | M3 | `/usr/lib/python3.11/lib2to3/refactor.py` | Secreto en claro (tokens) |
| 149 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/Cryptodome/IO/PEM.py` | Secreto en claro (passphrase) |
| 150 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/Cryptodome/IO/PKCS8.py` | Secreto en claro (passphrase) |
| 151 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/Cryptodome/IO/_PBES.py` | Secreto en claro (passphrase) |
| 152 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/Cryptodome/IO/_PBES.py` | Secreto en claro (passphrase) |
| 153 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/Cryptodome/IO/_PBES.py` | Secreto en claro (passphrase) |
| 154 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/Cryptodome/PublicKey/DSA.py` | Secreto en claro (passphrase) |
| 155 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/Cryptodome/PublicKey/ECC.py` | Secreto en claro (passphrase) |
| 156 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/Cryptodome/PublicKey/ECC.py` | Secreto en claro (passphrase) |
| 157 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/Cryptodome/PublicKey/ECC.py` | Secreto en claro (passphrase) |
| 158 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/Cryptodome/PublicKey/ECC.py` | Secreto en claro (passphrase) |
| 159 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/Cryptodome/PublicKey/RSA.py` | Secreto en claro (passphrase) |
| 160 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/Cryptodome/PublicKey/_openssh.py` | Secreto en claro (pwd_sha512) |
| 161 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/Cryptodome/SelfTest/Protocol/test_KDF.py` | Secreto en claro (password) |
| 162 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/Cryptodome/SelfTest/Protocol/test_SecretSharing.py` | Secreto en claro (secret2) |
| 163 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/Cryptodome/SelfTest/Protocol/test_SecretSharing.py` | Secreto en claro (secret3) |
| 164 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/Cryptodome/SelfTest/Protocol/test_SecretSharing.py` | Secreto en claro (secret2) |
| 165 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/Cryptodome/SelfTest/PublicKey/test_import_DSA.py` | Secreto en claro (passphrase) |
| 166 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/Cryptodome/SelfTest/PublicKey/test_import_DSA.py` | Secreto en claro (passphrase) |
| 167 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/Cryptodome/SelfTest/PublicKey/test_import_DSA.py` | Secreto en claro (passphrase) |
| 168 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/Cryptodome/SelfTest/PublicKey/test_import_ECC.py` | Secreto en claro (passphrase) |
| 169 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/Cryptodome/SelfTest/PublicKey/test_import_ECC.py` | Secreto en claro (passphrase) |
| 170 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/Cryptodome/SelfTest/PublicKey/test_import_ECC.py` | Secreto en claro (passphrase) |
| 171 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/Cryptodome/SelfTest/PublicKey/test_import_ECC.py` | Secreto en claro (passphrase) |
| 172 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/Cryptodome/SelfTest/PublicKey/test_import_ECC.py` | Secreto en claro (passphrase) |
| 173 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/Cryptodome/SelfTest/PublicKey/test_import_ECC.py` | Secreto en claro (passphrase) |
| 174 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/Cryptodome/SelfTest/PublicKey/test_import_ECC.py` | Secreto en claro (passphrase) |
| 175 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/Cryptodome/SelfTest/PublicKey/test_import_ECC.py` | Secreto en claro (passphrase) |
| 176 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/Cryptodome/SelfTest/PublicKey/test_import_ECC.py` | Secreto en claro (passphrase) |
| 177 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/Cryptodome/SelfTest/PublicKey/test_import_ECC.py` | Secreto en claro (passphrase) |
| 178 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/Cryptodome/SelfTest/loader.py` | Secreto en claro (token) |
| 179 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/PIL/PdfParser.py` | Secreto en claro (re_lit_str_token) |
| 180 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/apt/auth.py` | Secreto en claro (tmp_secret_keyring) |
| 181 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/aptsources/distinfo.py` | Secreto en claro (tokens) |
| 182 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/cryptography/fernet.py` | Secreto en claro (token) |
| 183 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/cryptography/fernet.py` | Secreto en claro (token) |
| 184 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/cryptography/fernet.py` | Secreto en claro (token) |
| 185 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/cryptography/fernet.py` | Secreto en claro (token) |
| 186 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/cryptography/hazmat/backends/openssl/backend.py` | Secreto en claro (password_ptr) |
| 187 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/cryptography/hazmat/backends/openssl/backend.py` | Secreto en claro (userdata.password) |
| 188 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/cryptography/hazmat/backends/openssl/backend.py` | Secreto en claro (password) |
| 189 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/cryptography/hazmat/backends/openssl/backend.py` | Secreto en claro (password) |
| 190 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/cryptography/hazmat/bindings/openssl/_conditional.py` | Secreto en claro (Cryptography_HAS_PSK) |
| 191 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/cryptography/hazmat/primitives/_serialization.py` | Secreto en claro (password) |
| 192 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/cryptography/hazmat/primitives/_serialization.py` | Secreto en claro (self.password) |
| 193 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/cryptography/hazmat/primitives/serialization/base.py` | Secreto en claro (password) |
| 194 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/cryptography/hazmat/primitives/serialization/base.py` | Secreto en claro (password) |
| 195 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/cryptography/hazmat/primitives/serialization/pkcs12.py` | Secreto en claro (password) |
| 196 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/cryptography/hazmat/primitives/serialization/ssh.py` | Secreto en claro (password) |
| 197 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/cryptography/hazmat/primitives/serialization/ssh.py` | Secreto en claro (secret) |
| 198 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/cryptography/hazmat/primitives/serialization/ssh.py` | Secreto en claro (password) |
| 199 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/cryptography/hazmat/primitives/serialization/ssh.py` | Secreto en claro (password) |
| 200 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/cryptography/x509/oid.py` | Secreto en claro (AttributeOID.CHALLENGE_PASSWORD) |
| 201 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/dns/edns.py` | Secreto en claro (tokens) |
| 202 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/dns/flags.py` | Secreto en claro (tokens) |
| 203 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/dns/message.py` | Secreto en claro (token) |
| 204 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/dns/message.py` | Secreto en claro (token) |
| 205 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/dns/message.py` | Secreto en claro (token) |
| 206 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/dns/message.py` | Secreto en claro (token) |
| 207 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/dns/message.py` | Secreto en claro (token) |
| 208 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/dns/message.py` | Secreto en claro (token) |
| 209 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/dns/message.py` | Secreto en claro (token) |
| 210 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/dns/message.py` | Secreto en claro (token) |
| 211 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/dns/message.py` | Secreto en claro (token) |
| 212 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/dns/message.py` | Secreto en claro (token) |
| 213 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/dns/rdata.py` | Secreto en claro (token) |
| 214 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/dns/rdata.py` | Secreto en claro (token) |
| 215 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/dns/rdata.py` | Secreto en claro (token) |
| 216 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/dns/rdtypes/ANY/ISDN.py` | Secreto en claro (tokens) |
| 217 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/dns/rdtypes/ANY/LOC.py` | Secreto en claro (tokens) |
| 218 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/dns/rdtypes/svcbbase.py` | Secreto en claro (token) |
| 219 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/dns/rdtypes/svcbbase.py` | Secreto en claro (token) |
| 220 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/dns/rdtypes/svcbbase.py` | Secreto en claro (token) |
| 221 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/dns/rdtypes/txtbase.py` | Secreto en claro (token) |
| 222 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/dns/resolver.py` | Secreto en claro (tokens) |
| 223 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/dns/tokenizer.py` | Secreto en claro (token) |
| 224 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/dns/tokenizer.py` | Secreto en claro (self.ungotten_token) |
| 225 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/dns/tokenizer.py` | Secreto en claro (token) |
| 226 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/dns/tokenizer.py` | Secreto en claro (token) |
| 227 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/dns/tokenizer.py` | Secreto en claro (token) |
| 228 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/dns/tokenizer.py` | Secreto en claro (token) |
| 229 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/dns/tokenizer.py` | Secreto en claro (max_tokens) |
| 230 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/dns/tokenizer.py` | Secreto en claro (token) |
| 231 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/dns/tokenizer.py` | Secreto en claro (token) |
| 232 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/dns/tokenizer.py` | Secreto en claro (token) |
| 233 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/dns/tsig.py` | Secreto en claro (token) |
| 234 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/dns/tsig.py` | Secreto en claro (secret) |
| 235 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/dns/tsig.py` | Secreto en claro (self.secret) |
| 236 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/dns/tsigkeyring.py` | Secreto en claro (text_secret) |
| 237 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/dns/zonefile.py` | Secreto en claro (token) |
| 238 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/dns/zonefile.py` | Secreto en claro (token) |
| 239 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/dns/zonefile.py` | Secreto en claro (token) |
| 240 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/dns/zonefile.py` | Secreto en claro (token) |
| 241 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/dns/zonefile.py` | Secreto en claro (token) |
| 242 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/dns/zonefile.py` | Secreto en claro (token) |
| 243 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/dns/zonefile.py` | Secreto en claro (token) |
| 244 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/dns/zonefile.py` | Secreto en claro (token) |
| 245 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/dns/zonefile.py` | Secreto en claro (token) |
| 246 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/dns/zonefile.py` | Secreto en claro (token) |
| 247 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/docutils/parsers/rst/directives/html.py` | Secreto en claro (tokens) |
| 248 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/docutils/parsers/rst/languages/lv.py` | Secreto en claro (apskats) |
| 249 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/docutils/parsers/rst/states.py` | Secreto en claro (tokens) |
| 250 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/docutils/utils/code_analyzer.py` | Secreto en claro (tokennames) |
| 251 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/docutils/utils/code_analyzer.py` | Secreto en claro (self.tokennames) |
| 252 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/docutils/utils/code_analyzer.py` | Secreto en claro (tokens) |
| 253 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/docutils/utils/code_analyzer.py` | Secreto en claro (self.tokens) |
| 254 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/docutils/utils/smartquotes.py` | Secreto en claro (prev_token_last_char) |
| 255 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/docutils/utils/smartquotes.py` | Secreto en claro (prev_token_last_char) |
| 256 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/docutils/utils/smartquotes.py` | Secreto en claro (token_match) |
| 257 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/docutils/utils/smartquotes.py` | Secreto en claro (token_match) |
| 258 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/docutils/writers/odf_odt/pygmentsformatter.py` | Secreto en claro (tokenclass) |
| 259 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/docutils/writers/odf_odt/pygmentsformatter.py` | Secreto en claro (tokenclass) |
| 260 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/gpg/constants/__init__.py` | Secreto en claro (STATUS_BAD_PASSPHRASE) |
| 261 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/gpg/constants/__init__.py` | Secreto en claro (STATUS_GOOD_PASSPHRASE) |
| 262 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/gpg/constants/__init__.py` | Secreto en claro (STATUS_MISSING_PASSPHRASE) |
| 263 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/gpg/constants/__init__.py` | Secreto en claro (STATUS_NEED_PASSPHRASE) |
| 264 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/gpg/constants/__init__.py` | Secreto en claro (STATUS_NEED_PASSPHRASE_PIN) |
| 265 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/gpg/constants/__init__.py` | Secreto en claro (STATUS_NEED_PASSPHRASE_SYM) |
| 266 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/gpg/constants/status.py` | Secreto en claro (BAD_PASSPHRASE) |
| 267 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/gpg/constants/status.py` | Secreto en claro (GOOD_PASSPHRASE) |
| 268 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/gpg/constants/status.py` | Secreto en claro (MISSING_PASSPHRASE) |
| 269 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/gpg/constants/status.py` | Secreto en claro (NEED_PASSPHRASE) |
| 270 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/gpg/constants/status.py` | Secreto en claro (NEED_PASSPHRASE_PIN) |
| 271 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/gpg/constants/status.py` | Secreto en claro (NEED_PASSPHRASE_SYM) |
| 272 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/gpg/core.py` | Secreto en claro (passphrase) |
| 273 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/gpg/core.py` | Secreto en claro (secret) |
| 274 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/gpg/gpgme.py` | Secreto en claro (GPGME_KEYLIST_MODE_WITH_SECRET) |
| 275 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/gpg/gpgme.py` | Secreto en claro (GPGME_EXPORT_MODE_SECRET) |
| 276 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/gpg/gpgme.py` | Secreto en claro (GPGME_IMPORT_SECRET) |
| 277 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/gpg/gpgme.py` | Secreto en claro (GPGME_CREATE_NOPASSWD) |
| 278 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/gpg/gpgme.py` | Secreto en claro (GPGME_DELETE_ALLOW_SECRET) |
| 279 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/gpg/gpgme.py` | Secreto en claro (GPGME_STATUS_NEED_PASSPHRASE) |
| 280 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/gpg/gpgme.py` | Secreto en claro (GPGME_STATUS_BAD_PASSPHRASE) |
| 281 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/gpg/gpgme.py` | Secreto en claro (GPGME_STATUS_NEED_PASSPHRASE_SYM) |
| 282 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/gpg/gpgme.py` | Secreto en claro (GPGME_STATUS_MISSING_PASSPHRASE) |
| 283 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/gpg/gpgme.py` | Secreto en claro (GPGME_STATUS_GOOD_PASSPHRASE) |
| 284 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/mako/ext/autohandler.py` | Secreto en claro (tokens) |
| 285 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/markdown/extensions/toc.py` | Secreto en claro (self.md.toc_tokens) |
| 286 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pkg_resources/_vendor/pyparsing.py` | Secreto en claro (tokensStart) |
| 287 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pkg_resources/_vendor/pyparsing.py` | Secreto en claro (tokens) |
| 288 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pkg_resources/_vendor/pyparsing.py` | Secreto en claro (tokensStart) |
| 289 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pkg_resources/_vendor/pyparsing.py` | Secreto en claro (tokens) |
| 290 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pkg_resources/_vendor/pyparsing.py` | Secreto en claro (tokens) |
| 291 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pkg_resources/_vendor/pyparsing.py` | Secreto en claro (tokens) |
| 292 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pkg_resources/_vendor/pyparsing.py` | Secreto en claro (tokens) |
| 293 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pkg_resources/_vendor/pyparsing.py` | Secreto en claro (exprtokens) |
| 294 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pkg_resources/_vendor/pyparsing.py` | Secreto en claro (exprtokens) |
| 295 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pkg_resources/_vendor/pyparsing.py` | Secreto en claro (tokens) |
| 296 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/filters/__init__.py` | Secreto en claro (tokentype) |
| 297 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/filters/__init__.py` | Secreto en claro (tokentype) |
| 298 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/filters/__init__.py` | Secreto en claro (self.tokentype) |
| 299 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/filters/__init__.py` | Secreto en claro (tokenmerge) |
| 300 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/formatters/svg.py` | Secreto en claro (otokentype) |
| 301 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/formatters/svg.py` | Secreto en claro (tokentype) |
| 302 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/lexer.py` | Secreto en claro (tokens) |
| 303 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/lexer.py` | Secreto en claro (token) |
| 304 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/lexer.py` | Secreto en claro (tokendefs) |
| 305 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/lexer.py` | Secreto en claro (tokendefs) |
| 306 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/lexer.py` | Secreto en claro (cls._tokens) |
| 307 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/lexer.py` | Secreto en claro (tokendefs) |
| 308 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/lexer.py` | Secreto en claro (statetokens) |
| 309 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/lexer.py` | Secreto en claro (statetokens) |
| 310 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/lexer.py` | Secreto en claro (statetokens) |
| 311 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/lexer.py` | Secreto en claro (tokendefs) |
| 312 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/lexers/c_cpp.py` | Secreto en claro (token) |
| 313 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/lexers/c_cpp.py` | Secreto en claro (token) |
| 314 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/lexers/c_cpp.py` | Secreto en claro (token) |
| 315 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/lexers/c_cpp.py` | Secreto en claro (token) |
| 316 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/lexers/c_like.py` | Secreto en claro (token) |
| 317 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/lexers/c_like.py` | Secreto en claro (token) |
| 318 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/lexers/c_like.py` | Secreto en claro (token) |
| 319 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/lexers/c_like.py` | Secreto en claro (token) |
| 320 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/lexers/c_like.py` | Secreto en claro (token) |
| 321 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/lexers/c_like.py` | Secreto en claro (token) |
| 322 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/lexers/csound.py` | Secreto en claro (type_annotation_token) |
| 323 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/lexers/csound.py` | Secreto en claro (type_annotation_token) |
| 324 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/lexers/dotnet.py` | Secreto en claro (self._tokens) |
| 325 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/lexers/dotnet.py` | Secreto en claro (self._tokens) |
| 326 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/lexers/dotnet.py` | Secreto en claro (self._tokens) |
| 327 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/lexers/dotnet.py` | Secreto en claro (self._tokens) |
| 328 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/lexers/erlang.py` | Secreto en claro (token) |
| 329 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/lexers/erlang.py` | Secreto en claro (token) |
| 330 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/lexers/graphics.py` | Secreto en claro (token) |
| 331 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/lexers/graphics.py` | Secreto en claro (token) |
| 332 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/lexers/haskell.py` | Secreto en claro (tokenType) |
| 333 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/lexers/haskell.py` | Secreto en claro (tokenTypeDef) |
| 334 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/lexers/haskell.py` | Secreto en claro (tokenConstructor) |
| 335 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/lexers/int_fiction.py` | Secreto en claro (previous_token) |
| 336 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/lexers/int_fiction.py` | Secreto en claro (self._tokens) |
| 337 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/lexers/int_fiction.py` | Secreto en claro (self._tokens) |
| 338 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/lexers/int_fiction.py` | Secreto en claro (token) |
| 339 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/lexers/int_fiction.py` | Secreto en claro (token) |
| 340 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/lexers/int_fiction.py` | Secreto en claro (host_token) |
| 341 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/lexers/int_fiction.py` | Secreto en claro (token) |
| 342 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/lexers/lilypond.py` | Secreto en claro (token) |
| 343 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/lexers/lilypond.py` | Secreto en claro (token) |
| 344 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/lexers/lisp.py` | Secreto en claro (tokens) |
| 345 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/lexers/lisp.py` | Secreto en claro (tokens) |
| 346 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/lexers/lisp.py` | Secreto en claro (tokens) |
| 347 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/lexers/lisp.py` | Secreto en claro (token) |
| 348 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/lexers/lisp.py` | Secreto en claro (token) |
| 349 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/lexers/lisp.py` | Secreto en claro (token) |
| 350 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/lexers/lisp.py` | Secreto en claro (token) |
| 351 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/lexers/lisp.py` | Secreto en claro (token) |
| 352 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/lexers/lisp.py` | Secreto en claro (token) |
| 353 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/lexers/lisp.py` | Secreto en claro (token) |
| 354 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/lexers/ml.py` | Secreto en claro (token) |
| 355 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/lexers/ml.py` | Secreto en claro (token) |
| 356 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/lexers/ml.py` | Secreto en claro (token) |
| 357 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/lexers/ml.py` | Secreto en claro (token) |
| 358 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/lexers/ml.py` | Secreto en claro (token) |
| 359 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/lexers/ml.py` | Secreto en claro (token) |
| 360 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/lexers/ml.py` | Secreto en claro (token) |
| 361 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/lexers/ml.py` | Secreto en claro (token) |
| 362 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/lexers/modula2.py` | Secreto en claro (token) |
| 363 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/lexers/modula2.py` | Secreto en claro (token) |
| 364 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/lexers/modula2.py` | Secreto en claro (token) |
| 365 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/lexers/modula2.py` | Secreto en claro (token) |
| 366 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/lexers/modula2.py` | Secreto en claro (token) |
| 367 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/lexers/modula2.py` | Secreto en claro (token) |
| 368 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/lexers/modula2.py` | Secreto en claro (token) |
| 369 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/lexers/modula2.py` | Secreto en claro (token) |
| 370 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/lexers/modula2.py` | Secreto en claro (token) |
| 371 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/lexers/modula2.py` | Secreto en claro (token) |
| 372 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/lexers/objective.py` | Secreto en claro (token) |
| 373 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/lexers/objective.py` | Secreto en claro (token) |
| 374 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/lexers/pascal.py` | Secreto en claro (token) |
| 375 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/lexers/pascal.py` | Secreto en claro (token) |
| 376 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/lexers/pascal.py` | Secreto en claro (token) |
| 377 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/lexers/pascal.py` | Secreto en claro (token) |
| 378 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/lexers/pascal.py` | Secreto en claro (token) |
| 379 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/lexers/pascal.py` | Secreto en claro (token) |
| 380 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/lexers/pascal.py` | Secreto en claro (token) |
| 381 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/lexers/pascal.py` | Secreto en claro (token) |
| 382 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/lexers/pascal.py` | Secreto en claro (token) |
| 383 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/lexers/pascal.py` | Secreto en claro (token) |
| 384 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/lexers/pawn.py` | Secreto en claro (token) |
| 385 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/lexers/pawn.py` | Secreto en claro (token) |
| 386 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/lexers/robotframework.py` | Secreto en claro (values_and_tokens) |
| 387 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/lexers/robotframework.py` | Secreto en claro (values_and_tokens) |
| 388 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/lexers/robotframework.py` | Secreto en claro (token) |
| 389 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/lexers/robotframework.py` | Secreto en claro (prev_tokenizer) |
| 390 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/lexers/robotframework.py` | Secreto en claro (self._tokenizer) |
| 391 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/lexers/robotframework.py` | Secreto en claro (self._prev_tokenizer) |
| 392 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/lexers/robotframework.py` | Secreto en claro (self._tokenizer) |
| 393 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/lexers/robotframework.py` | Secreto en claro (prev_tokenizer) |
| 394 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/lexers/robotframework.py` | Secreto en claro (_tokenizer_class) |
| 395 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/lexers/robotframework.py` | Secreto en claro (_tokenizer_class) |
| 396 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/lexers/scripting.py` | Secreto en claro (token) |
| 397 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/lexers/shell.py` | Secreto en claro (_core_token) |
| 398 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/lexers/shell.py` | Secreto en claro (_core_token_compound) |
| 399 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/lexers/shell.py` | Secreto en claro (_stoken) |
| 400 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/lexers/shell.py` | Secreto en claro (_token) |
| 401 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/lexers/shell.py` | Secreto en claro (_core_token_compound) |
| 402 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/lexers/shell.py` | Secreto en claro (_stoken) |
| 403 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/lexers/sql.py` | Secreto en claro (out_token) |
| 404 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/lexers/sql.py` | Secreto en claro (out_token) |
| 405 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/lexers/templates.py` | Secreto en claro (tokens) |
| 406 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/styles/lilypond.py` | Secreto en claro (Token.Keyword) |
| 407 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/styles/lilypond.py` | Secreto en claro (Token.Comment) |
| 408 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/styles/lilypond.py` | Secreto en claro (Token.String.Symbol) |
| 409 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/styles/lilypond.py` | Secreto en claro (Token.Name.Builtin.MusicCommand) |
| 410 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/styles/lilypond.py` | Secreto en claro (Token.Name.Builtin.PaperVariable) |
| 411 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/styles/lilypond.py` | Secreto en claro (Token.Name.Builtin.HeaderVariable) |
| 412 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/styles/lilypond.py` | Secreto en claro (Token.Name.Builtin.MusicFunction) |
| 413 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/styles/lilypond.py` | Secreto en claro (Token.Name.Builtin.Clef) |
| 414 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/styles/lilypond.py` | Secreto en claro (Token.Name.Builtin.Scale) |
| 415 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/styles/lilypond.py` | Secreto en claro (Token.Name.Builtin.SchemeFunction) |
| 416 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/styles/solarized.py` | Secreto en claro (Token) |
| 417 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/token.py` | Secreto en claro (Token.Token) |
| 418 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/token.py` | Secreto en claro (Token.String) |
| 419 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/pygments/token.py` | Secreto en claro (Token.Number) |
| 420 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/requests/adapters.py` | Secreto en claro (password) |
| 421 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/requests/auth.py` | Secreto en claro (password) |
| 422 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/requests/auth.py` | Secreto en claro (self.password) |
| 423 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/requests/auth.py` | Secreto en claro (self.password) |
| 424 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/requests/utils.py` | Secreto en claro (tokens) |
| 425 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/requests_toolbelt/adapters/x509.py` | Secreto en claro (password) |
| 426 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/requests_toolbelt/adapters/x509.py` | Secreto en claro (password_bytes) |
| 427 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/requests_toolbelt/adapters/x509.py` | Secreto en claro (password_bytes) |
| 428 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/requests_toolbelt/auth/guess.py` | Secreto en claro (self.password) |
| 429 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/requests_toolbelt/auth/guess.py` | Secreto en claro (proxy_password) |
| 430 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/requests_toolbelt/auth/guess.py` | Secreto en claro (self.proxy_password) |
| 431 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/requests_toolbelt/auth/guess.py` | Secreto en claro (password) |
| 432 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/__init__.py` | Secreto en claro (generate_random_password) |
| 433 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/__init__.py` | Secreto en claro (generate_random_machine_password) |
| 434 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/__init__.py` | Secreto en claro (check_password_quality) |
| 435 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/emulate/traffic.py` | Secreto en claro (self.badpassword_frequency) |
| 436 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/emulate/traffic.py` | Secreto en claro (unicodePwd) |
| 437 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/emulate/traffic.py` | Secreto en claro (unicodePwd) |
| 438 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/emulate/traffic_packets.py` | Secreto en claro (pwd) |
| 439 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/emulate/traffic_packets.py` | Secreto en claro (pwd.length) |
| 440 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/emulate/traffic_packets.py` | Secreto en claro (pwd.data) |
| 441 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/gp_sec_ext.py` | Secreto en claro (MinimumPasswordAge) |
| 442 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/gp_sec_ext.py` | Secreto en claro (MaximumPasswordAge) |
| 443 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/gp_sec_ext.py` | Secreto en claro (MinimumPasswordLength) |
| 444 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/gp_sec_ext.py` | Secreto en claro (PasswordComplexity) |
| 445 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/join.py` | Secreto en claro (ctx.plaintext_secrets) |
| 446 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/join.py` | Secreto en claro (token_res) |
| 447 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/join.py` | Secreto en claro (newpassword) |
| 448 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/join.py` | Secreto en claro (newpassword) |
| 449 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/join.py` | Secreto en claro (plaintext_secrets) |
| 450 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/join.py` | Secreto en claro (clear_value.password) |
| 451 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/join.py` | Secreto en claro (clearTextPassword) |
| 452 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/join.py` | Secreto en claro (include_secrets) |
| 453 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/join.py` | Secreto en claro (include_secrets) |
| 454 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/netcmd/computer.py` | Secreto en claro (--password) |
| 455 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/netcmd/computer.py` | Secreto en claro (--password) |
| 456 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/netcmd/contact.py` | Secreto en claro (--password) |
| 457 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/netcmd/contact.py` | Secreto en claro (--password) |
| 458 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/netcmd/contact.py` | Secreto en claro (--password) |
| 459 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/netcmd/domain.py` | Secreto en claro (plaintext_secrets) |
| 460 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/netcmd/domain.py` | Secreto en claro (plaintext_secrets) |
| 461 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/netcmd/domain.py` | Secreto en claro (plaintext_secrets) |
| 462 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/netcmd/domain.py` | Secreto en claro (plaintext_secrets) |
| 463 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/netcmd/domain.py` | Secreto en claro (plaintext_secrets) |
| 464 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/netcmd/domain.py` | Secreto en claro (max_pwd_age_ticks) |
| 465 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/netcmd/domain.py` | Secreto en claro (min_pwd_age_ticks) |
| 466 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/netcmd/domain.py` | Secreto en claro (pwd_props) |
| 467 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/netcmd/domain.py` | Secreto en claro (pwd_props) |
| 468 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/netcmd/domain.py` | Secreto en claro (pwd_props) |
| 469 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/netcmd/domain_backup.py` | Secreto en claro (include_secrets) |
| 470 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/netcmd/domain_backup.py` | Secreto en claro (secrets_path) |
| 471 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/netcmd/domain_backup.py` | Secreto en claro (include_secrets) |
| 472 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/netcmd/domain_backup.py` | Secreto en claro (secrets_path) |
| 473 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/netcmd/drs.py` | Secreto en claro (include_secrets) |
| 474 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/netcmd/dsacl.py` | Secreto en claro (ro-repl-secret-sync) |
| 475 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/netcmd/gpo.py` | Secreto en claro (token) |
| 476 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/netcmd/gpo.py` | Secreto en claro (nopassword) |
| 477 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/netcmd/gpo.py` | Secreto en claro (nopassword) |
| 478 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/netcmd/gpo.py` | Secreto en claro (MinimumPasswordAge) |
| 479 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/netcmd/gpo.py` | Secreto en claro (MaximumPasswordAge) |
| 480 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/netcmd/gpo.py` | Secreto en claro (MinimumPasswordLength) |
| 481 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/netcmd/gpo.py` | Secreto en claro (PasswordComplexity) |
| 482 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/netcmd/group.py` | Secreto en claro (--password) |
| 483 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/netcmd/group.py` | Secreto en claro (--password) |
| 484 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/netcmd/pso.py` | Secreto en claro (max_pwd_age) |
| 485 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/netcmd/pso.py` | Secreto en claro (min_pwd_length) |
| 486 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/netcmd/pso.py` | Secreto en claro (min_pwd_length) |
| 487 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/netcmd/pso.py` | Secreto en claro (min_pwd_age) |
| 488 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/netcmd/pso.py` | Secreto en claro (min_pwd_ticks) |
| 489 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/netcmd/pso.py` | Secreto en claro (max_pwd_ticks) |
| 490 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/netcmd/pso.py` | Secreto en claro (max_pwd_age) |
| 491 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/netcmd/pso.py` | Secreto en claro (min_pwd_length) |
| 492 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/netcmd/pso.py` | Secreto en claro (min_pwd_length) |
| 493 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/netcmd/pso.py` | Secreto en claro (min_pwd_age) |
| 494 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/netcmd/schema.py` | Secreto en claro (fPARTITIONSECRET) |
| 495 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/netcmd/user.py` | Secreto en claro (force_password_change_at_next_login_req) |
| 496 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/netcmd/user.py` | Secreto en claro (--password) |
| 497 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/netcmd/user.py` | Secreto en claro (--password) |
| 498 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/netcmd/user.py` | Secreto en claro (--password) |
| 499 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/netcmd/user.py` | Secreto en claro (--password) |
| 500 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/netcmd/user.py` | Secreto en claro (--password) |
| 501 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/netcmd/user.py` | Secreto en claro (--password) |
| 502 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/netcmd/user.py` | Secreto en claro (newpassword) |
| 503 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/netcmd/user.py` | Secreto en claro (old_password) |
| 504 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/netcmd/user.py` | Secreto en claro (password) |
| 505 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/provision/__init__.py` | Secreto en claro (paths.secrets) |
| 506 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/provision/__init__.py` | Secreto en claro (paths.encrypted_secrets_key_path) |
| 507 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/provision/__init__.py` | Secreto en claro (plaintext_secrets) |
| 508 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/provision/__init__.py` | Secreto en claro (plaintext_secrets) |
| 509 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/samdb.py` | Secreto en claro (password) |
| 510 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/samdb.py` | Secreto en claro (force_password_change_at_next_login_req) |
| 511 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/samdb.py` | Secreto en claro (setpassword) |
| 512 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/samdb.py` | Secreto en claro (password) |
| 513 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/samdb.py` | Secreto en claro (password) |
| 514 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/__init__.py` | Secreto en claro (env_password) |
| 515 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/audit_log_dsdb.py` | Secreto en claro (minPwdAge) |
| 516 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/audit_log_dsdb.py` | Secreto en claro (userPassword) |
| 517 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/audit_log_dsdb.py` | Secreto en claro (password) |
| 518 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/audit_log_dsdb.py` | Secreto en claro (newpassword) |
| 519 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/audit_log_dsdb.py` | Secreto en claro (oldpassword) |
| 520 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/audit_log_dsdb.py` | Secreto en claro (password) |
| 521 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/audit_log_dsdb.py` | Secreto en claro (newpassword) |
| 522 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/audit_log_dsdb.py` | Secreto en claro (new_password) |
| 523 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/audit_log_dsdb.py` | Secreto en claro (new_password) |
| 524 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/audit_log_dsdb.py` | Secreto en claro (secret_name) |
| 525 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/audit_log_pass_change.py` | Secreto en claro (minPwdAge) |
| 526 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/audit_log_pass_change.py` | Secreto en claro (userPassword) |
| 527 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/audit_log_pass_change.py` | Secreto en claro (password) |
| 528 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/audit_log_pass_change.py` | Secreto en claro (newpassword) |
| 529 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/audit_log_pass_change.py` | Secreto en claro (oldpassword) |
| 530 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/audit_log_pass_change.py` | Secreto en claro (password) |
| 531 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/audit_log_pass_change.py` | Secreto en claro (newpassword) |
| 532 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/audit_log_pass_change.py` | Secreto en claro (password) |
| 533 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/audit_log_pass_change.py` | Secreto en claro (newpassword) |
| 534 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/audit_log_pass_change.py` | Secreto en claro (new_password) |
| 535 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/auth_log.py` | Secreto en claro (password) |
| 536 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/auth_log.py` | Secreto en claro (password) |
| 537 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/auth_log.py` | Secreto en claro (password) |
| 538 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/auth_log.py` | Secreto en claro (password) |
| 539 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/auth_log.py` | Secreto en claro (password) |
| 540 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/auth_log.py` | Secreto en claro (password) |
| 541 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/auth_log.py` | Secreto en claro (password) |
| 542 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/auth_log.py` | Secreto en claro (password) |
| 543 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/auth_log.py` | Secreto en claro (password) |
| 544 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/auth_log.py` | Secreto en claro (password) |
| 545 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/auth_log_netlogon.py` | Secreto en claro (unicodePwd) |
| 546 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/auth_log_netlogon_bad_creds.py` | Secreto en claro (unicodePwd) |
| 547 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/auth_log_pass_change.py` | Secreto en claro (userPassword) |
| 548 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/auth_log_pass_change.py` | Secreto en claro (password) |
| 549 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/auth_log_pass_change.py` | Secreto en claro (newpassword) |
| 550 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/auth_log_pass_change.py` | Secreto en claro (oldpassword) |
| 551 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/auth_log_pass_change.py` | Secreto en claro (password) |
| 552 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/auth_log_pass_change.py` | Secreto en claro (newpassword) |
| 553 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/auth_log_pass_change.py` | Secreto en claro (oldpassword) |
| 554 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/auth_log_pass_change.py` | Secreto en claro (password) |
| 555 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/auth_log_pass_change.py` | Secreto en claro (newpassword) |
| 556 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/auth_log_pass_change.py` | Secreto en claro (oldpassword) |
| 557 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/auth_log_samlogon.py` | Secreto en claro (unicodePwd) |
| 558 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/auth_log_winbind.py` | Secreto en claro (unicodePwd) |
| 559 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/blackbox/bug13653.py` | Secreto en claro (password) |
| 560 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/blackbox/bug13653.py` | Secreto en claro (password) |
| 561 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/blackbox/mdsearch.py` | Secreto en claro (password) |
| 562 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/blackbox/smbcacls.py` | Secreto en claro (self.passwd) |
| 563 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/blackbox/traffic_replay.py` | Secreto en claro (--fixed-password) |
| 564 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/blackbox/traffic_replay.py` | Secreto en claro (PASSWORD) |
| 565 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/cred_opt.py` | Secreto en claro (password_opt) |
| 566 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/cred_opt.py` | Secreto en claro (clear_password_opt) |
| 567 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/credentials.py` | Secreto en claro (password) |
| 568 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/credentials.py` | Secreto en claro (password) |
| 569 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/credentials.py` | Secreto en claro (password) |
| 570 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/credentials.py` | Secreto en claro (password) |
| 571 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/credentials.py` | Secreto en claro (password) |
| 572 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/credentials.py` | Secreto en claro (passwd_file_name) |
| 573 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/credentials.py` | Secreto en claro (password) |
| 574 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/credentials.py` | Secreto en claro (passwd_file_name) |
| 575 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/credentials.py` | Secreto en claro (password) |
| 576 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/credentials.py` | Secreto en claro (passwd_file_name) |
| 577 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/dcerpc/binding.py` | Secreto en claro (password) |
| 578 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/dcerpc/createtrustrelax.py` | Secreto en claro (password) |
| 579 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/dcerpc/createtrustrelax.py` | Secreto en claro (password_blob) |
| 580 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/dcerpc/createtrustrelax.py` | Secreto en claro (clear_value.password) |
| 581 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/dcerpc/integer.py` | Secreto en claro (s.max_password_age) |
| 582 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/dcerpc/integer.py` | Secreto en claro (s.max_password_age) |
| 583 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/dcerpc/integer.py` | Secreto en claro (s.max_password_age) |
| 584 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/dcerpc/raw_testcase.py` | Secreto en claro (password) |
| 585 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/dcerpc/samr_change_password.py` | Secreto en claro (self.remote_password) |
| 586 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/dcerpc/samr_change_password.py` | Secreto en claro (password) |
| 587 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/dcerpc/samr_change_password.py` | Secreto en claro (password) |
| 588 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/dcerpc/samr_change_password.py` | Secreto en claro (info.password) |
| 589 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/dcerpc/samr_change_password.py` | Secreto en claro (password) |
| 590 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/dcerpc/samr_change_password.py` | Secreto en claro (password) |
| 591 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/dcerpc/samr_change_password.py` | Secreto en claro (info.password) |
| 592 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/domain_backup.py` | Secreto en claro (secrets_path) |
| 593 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/domain_backup.py` | Secreto en claro (expect_secrets) |
| 594 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/domain_backup.py` | Secreto en claro (expect_secrets) |
| 595 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/domain_backup.py` | Secreto en claro (expect_secrets) |
| 596 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/domain_backup.py` | Secreto en claro (expect_secrets) |
| 597 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/domain_backup_offline.py` | Secreto en claro (password) |
| 598 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/domain_backup_offline.py` | Secreto en claro (password) |
| 599 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/dsdb.py` | Secreto en claro (password) |
| 600 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/glue.py` | Secreto en claro (password) |
| 601 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/gpo.py` | Secreto en claro (nMinimumPasswordAge) |
| 602 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/gpo.py` | Secreto en claro (nMinimumPasswordAge) |
| 603 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/group_audit.py` | Secreto en claro (minPwdAge) |
| 604 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/group_audit.py` | Secreto en claro (userPassword) |
| 605 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/krb5/as_req_tests.py` | Secreto en claro (preauth_key) |
| 606 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/krb5/as_req_tests.py` | Secreto en claro (preauth_key) |
| 607 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/krb5/fast_tests.py` | Secreto en claro (preauth_key) |
| 608 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/krb5/fast_tests.py` | Secreto en claro (preauth_key) |
| 609 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/krb5/kdc_base_test.py` | Secreto en claro (unicodePwd) |
| 610 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/krb5/kdc_base_test.py` | Secreto en claro (newpassword) |
| 611 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/krb5/kdc_base_test.py` | Secreto en claro (pwd) |
| 612 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/krb5/kdc_base_test.py` | Secreto en claro (expired_password) |
| 613 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/krb5/kdc_base_test.py` | Secreto en claro (allow_missing_password) |
| 614 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/krb5/kdc_base_test.py` | Secreto en claro (allow_missing_password) |
| 615 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/krb5/kdc_base_test.py` | Secreto en claro (allow_missing_password) |
| 616 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/krb5/kdc_base_test.py` | Secreto en claro (preauth_key) |
| 617 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/krb5/kdc_base_test.py` | Secreto en claro (preauth_key) |
| 618 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/krb5/kdc_tgs_tests.py` | Secreto en claro (preauth_key) |
| 619 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/krb5/kdc_tgs_tests.py` | Secreto en claro (preauth_key) |
| 620 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/krb5/kpasswd_tests.py` | Secreto en claro (minPwdAge) |
| 621 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/krb5/kpasswd_tests.py` | Secreto en claro (expired_password) |
| 622 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/krb5/kpasswd_tests.py` | Secreto en claro (new_password) |
| 623 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/krb5/raw_testcase.py` | Secreto en claro (password) |
| 624 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/krb5/raw_testcase.py` | Secreto en claro (allow_missing_password) |
| 625 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/krb5/raw_testcase.py` | Secreto en claro (allow_missing_password) |
| 626 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/krb5/raw_testcase.py` | Secreto en claro (allow_missing_password) |
| 627 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/krb5/raw_testcase.py` | Secreto en claro (allow_missing_password) |
| 628 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/krb5/raw_testcase.py` | Secreto en claro (allow_missing_password) |
| 629 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/krb5/raw_testcase.py` | Secreto en claro (allow_missing_password) |
| 630 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/krb5/raw_testcase.py` | Secreto en claro (password) |
| 631 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/krb5/raw_testcase.py` | Secreto en claro (pwd) |
| 632 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/krb5/raw_testcase.py` | Secreto en claro (password) |
| 633 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/krb5/rfc4120_pyasn1.py` | Secreto en claro (ChangePasswdDataMS.componentType) |
| 634 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/krb5/simple_tests.py` | Secreto en claro (allow_missing_password) |
| 635 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/krb5/test_ccache.py` | Secreto en claro (token) |
| 636 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/krb5/test_ccache.py` | Secreto en claro (token_sids) |
| 637 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/krb5/test_idmap_nss.py` | Secreto en claro (allow_missing_password) |
| 638 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/krb5/test_idmap_nss.py` | Secreto en claro (allow_missing_password) |
| 639 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/krb5/test_idmap_nss.py` | Secreto en claro (allow_missing_password) |
| 640 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/krb5/test_ldap.py` | Secreto en claro (token_groups) |
| 641 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/krb5_credentials.py` | Secreto en claro (unicodePwd) |
| 642 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/ldap_raw.py` | Secreto en claro (self.password) |
| 643 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/ldap_raw.py` | Secreto en claro (password) |
| 644 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/ldap_spn.py` | Secreto en claro (password) |
| 645 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/ntlm_auth.py` | Secreto en claro (self.password) |
| 646 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/ntlm_auth.py` | Secreto en claro (password) |
| 647 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/ntlm_auth.py` | Secreto en claro (client_password) |
| 648 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/ntlm_auth.py` | Secreto en claro (server_password) |
| 649 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/ntlm_auth.py` | Secreto en claro (password) |
| 650 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/ntlm_auth.py` | Secreto en claro (client_password) |
| 651 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/ntlm_auth.py` | Secreto en claro (server_password) |
| 652 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/ntlm_auth.py` | Secreto en claro (client_password) |
| 653 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/ntlm_auth.py` | Secreto en claro (password) |
| 654 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/ntlm_auth.py` | Secreto en claro (client_password) |
| 655 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/ntlm_auth_krb5.py` | Secreto en claro (client_password) |
| 656 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/ntlm_auth_krb5.py` | Secreto en claro (client_password) |
| 657 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/pam_winbind.py` | Secreto en claro (password) |
| 658 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/pam_winbind.py` | Secreto en claro (password) |
| 659 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/pam_winbind.py` | Secreto en claro (password) |
| 660 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/pam_winbind_chauthtok.py` | Secreto en claro (password) |
| 661 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/pam_winbind_chauthtok.py` | Secreto en claro (newpassword) |
| 662 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/pam_winbind_warn_pwd_expire.py` | Secreto en claro (password) |
| 663 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/password_hash.py` | Secreto en claro (pwdProperties) |
| 664 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/password_hash.py` | Secreto en claro (pwdProperties) |
| 665 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/password_hash.py` | Secreto en claro (userPassword) |
| 666 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/password_hash_gpgme.py` | Secreto en claro (password) |
| 667 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/password_hash_gpgme.py` | Secreto en claro (password) |
| 668 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/password_hash_gpgme.py` | Secreto en claro (new_password) |
| 669 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/password_hash_gpgme.py` | Secreto en claro (new_password) |
| 670 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/password_hash_gpgme.py` | Secreto en claro (password) |
| 671 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/password_hash_gpgme.py` | Secreto en claro (new_password) |
| 672 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/password_hash_gpgme.py` | Secreto en claro (new_password) |
| 673 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/password_hash_gpgme.py` | Secreto en claro (password) |
| 674 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/password_hash_ldap.py` | Secreto en claro (PASSWORD) |
| 675 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/password_test.py` | Secreto en claro (minPwdAge) |
| 676 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/prefork_restart.py` | Secreto en claro (unicodePwd) |
| 677 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/provision.py` | Secreto en claro (paths.secrets) |
| 678 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/provision.py` | Secreto en claro (secrets_tdb_path) |
| 679 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/provision.py` | Secreto en claro (paths.secrets) |
| 680 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/provision.py` | Secreto en claro (password) |
| 681 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/pso.py` | Secreto en claro (initial_password) |
| 682 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/pso.py` | Secreto en claro (self.all_old_passwords) |
| 683 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/pso.py` | Secreto en claro (self.pwd_history) |
| 684 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/pso.py` | Secreto en claro (self.pwd_history) |
| 685 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/pso.py` | Secreto en claro (self.pwd_history) |
| 686 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/pso.py` | Secreto en claro (self.password_len) |
| 687 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/pso.py` | Secreto en claro (self.password_age_min) |
| 688 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/pso.py` | Secreto en claro (self.password_age_max) |
| 689 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/py_credentials.py` | Secreto en claro (pwd) |
| 690 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/py_credentials.py` | Secreto en claro (pwd.length) |
| 691 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/py_credentials.py` | Secreto en claro (pwd.data) |
| 692 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/py_credentials.py` | Secreto en claro (unicodePwd) |
| 693 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/py_credentials.py` | Secreto en claro (unicodePwd) |
| 694 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/samba3sam.py` | Secreto en claro (sambaUnicodePwd) |
| 695 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/samba3sam.py` | Secreto en claro (sambaUnicodePwd) |
| 696 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/samba3sam.py` | Secreto en claro (sambaUnicodePwd) |
| 697 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/samba3sam.py` | Secreto en claro (badPwdCount) |
| 698 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/samba3sam.py` | Secreto en claro (badPwdCount) |
| 699 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/samba_tool/group.py` | Secreto en claro (password) |
| 700 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/samba_tool/passwordsettings.py` | Secreto en claro (min_pwd_len) |
| 701 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/samba_tool/passwordsettings.py` | Secreto en claro (min_pwd_args) |
| 702 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/samba_tool/passwordsettings.py` | Secreto en claro (max_pwd_age) |
| 703 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/samba_tool/passwordsettings.py` | Secreto en claro (max_pwd_args) |
| 704 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/samba_tool/passwordsettings.py` | Secreto en claro (min_pwd_age) |
| 705 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/samba_tool/passwordsettings.py` | Secreto en claro (min_pwd_args) |
| 706 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/samba_tool/passwordsettings.py` | Secreto en claro (min_pwd_args) |
| 707 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/samba_tool/user.py` | Secreto en claro (newpasswd) |
| 708 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/samba_tool/user.py` | Secreto en claro (newpasswd) |
| 709 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/samba_tool/user.py` | Secreto en claro (unicodePwd) |
| 710 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/samba_tool/user.py` | Secreto en claro (unicodePwd) |
| 711 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/samba_tool/user.py` | Secreto en claro (getpassword) |
| 712 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/samba_tool/user.py` | Secreto en claro (unicodePwd) |
| 713 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/samba_tool/user.py` | Secreto en claro (newpasswd) |
| 714 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/samba_tool/user.py` | Secreto en claro (pwd_last_set_time) |
| 715 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/samba_tool/user.py` | Secreto en claro (pwd_expires_time) |
| 716 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/samba_tool/user.py` | Secreto en claro (password) |
| 717 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/samba_tool/user_check_password_script.py` | Secreto en claro (self.old_min_pwd_age) |
| 718 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/samba_tool/user_check_password_script.py` | Secreto en claro (bad_password) |
| 719 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/samba_tool/user_check_password_script.py` | Secreto en claro (good_password) |
| 720 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/samba_tool/user_check_password_script.py` | Secreto en claro (bad_password) |
| 721 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/samba_tool/user_check_password_script.py` | Secreto en claro (good_password) |
| 722 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/samba_tool/user_virtualCryptSHA.py` | Secreto en claro (password) |
| 723 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/samba_tool/user_virtualCryptSHA_base.py` | Secreto en claro (password) |
| 724 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/security.py` | Secreto en claro (self.token) |
| 725 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/security.py` | Secreto en claro (token) |
| 726 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/tests/upgradeprovision.py` | Secreto en claro (self.secretsdb) |
| 727 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/upgrade.py` | Secreto en claro (secrets_db) |
| 728 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/upgrade.py` | Secreto en claro (admin_userdata.nt_passwd) |
| 729 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/upgrade.py` | Secreto en claro (admin_userdata.lanman_passwd) |
| 730 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/upgradehelpers.py` | Secreto en claro (secrets_msg) |
| 731 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/upgradehelpers.py` | Secreto en claro (secrets_msg) |
| 732 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/vgp_sudoers_ext.py` | Secreto en claro (nopassword) |
| 733 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/samba/vgp_sudoers_ext.py` | Secreto en claro (nopassword) |
| 734 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/urllib3/connection.py` | Secreto en claro (self.key_password) |
| 735 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/urllib3/connection.py` | Secreto en claro (self.key_password) |
| 736 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/urllib3/connection.py` | Secreto en claro (key_password) |
| 737 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/urllib3/connectionpool.py` | Secreto en claro (self.key_password) |
| 738 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/urllib3/connectionpool.py` | Secreto en claro (key_password) |
| 739 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/urllib3/connectionpool.py` | Secreto en claro (key_password) |
| 740 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/urllib3/contrib/_securetransport/bindings.py` | Secreto en claro (Security.kSecImportExportPassphrase) |
| 741 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/urllib3/contrib/_securetransport/low_level.py` | Secreto en claro (password) |
| 742 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/urllib3/contrib/pyopenssl.py` | Secreto en claro (password) |
| 743 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/urllib3/contrib/pyopenssl.py` | Secreto en claro (password) |
| 744 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/urllib3/contrib/securetransport.py` | Secreto en claro (password) |
| 745 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/urllib3/contrib/securetransport.py` | Secreto en claro (self._client_cert_passphrase) |
| 746 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/urllib3/contrib/socks.py` | Secreto en claro (proxy_password) |
| 747 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/urllib3/contrib/socks.py` | Secreto en claro (password) |
| 748 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/urllib3/contrib/socks.py` | Secreto en claro (password) |
| 749 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/yaml/parser.py` | Secreto en claro (token) |
| 750 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/yaml/parser.py` | Secreto en claro (token) |
| 751 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/yaml/parser.py` | Secreto en claro (token) |
| 752 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/yaml/parser.py` | Secreto en claro (token) |
| 753 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/yaml/parser.py` | Secreto en claro (token) |
| 754 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/yaml/parser.py` | Secreto en claro (token) |
| 755 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/yaml/parser.py` | Secreto en claro (token) |
| 756 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/yaml/parser.py` | Secreto en claro (token) |
| 757 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/yaml/parser.py` | Secreto en claro (token) |
| 758 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/yaml/parser.py` | Secreto en claro (token) |
| 759 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/yaml/scanner.py` | Secreto en claro (self.token_number) |
| 760 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/yaml/scanner.py` | Secreto en claro (min_token_number) |
| 761 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/yaml/scanner.py` | Secreto en claro (token_number) |
| 762 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/YoutubeDL.py` | Secreto en claro (password) |
| 763 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/YoutubeDL.py` | Secreto en claro (videopassword) |
| 764 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/YoutubeDL.py` | Secreto en claro (ap_password) |
| 765 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/YoutubeDL.py` | Secreto en claro (self.tokens) |
| 766 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/__init__.py` | Secreto en claro (password) |
| 767 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/__init__.py` | Secreto en claro (videopassword) |
| 768 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/__init__.py` | Secreto en claro (ap_password) |
| 769 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/abc.py` | Secreto en claro (token) |
| 770 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/adn.py` | Secreto en claro (password) |
| 771 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/adn.py` | Secreto en claro (password) |
| 772 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/adn.py` | Secreto en claro (token) |
| 773 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/adn.py` | Secreto en claro (x-player-refresh-token) |
| 774 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/adn.py` | Secreto en claro (X-Player-Token) |
| 775 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/adobepass.py` | Secreto en claro (password_field) |
| 776 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/adobepass.py` | Secreto en claro (password_field) |
| 777 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/adobepass.py` | Secreto en claro (password_field) |
| 778 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/adobepass.py` | Secreto en claro (password_field) |
| 779 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/adobepass.py` | Secreto en claro (password_field) |
| 780 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/adobepass.py` | Secreto en claro (password_field) |
| 781 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/adobepass.py` | Secreto en claro (password_field) |
| 782 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/adobepass.py` | Secreto en claro (password_field) |
| 783 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/adobepass.py` | Secreto en claro (password_field) |
| 784 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/adobepass.py` | Secreto en claro (authn_token) |
| 785 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/aenetworks.py` | Secreto en claro (_THEPLATFORM_SECRET) |
| 786 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/afreecatv.py` | Secreto en claro (password) |
| 787 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/afreecatv.py` | Secreto en claro (szPassword) |
| 788 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/americastestkitchen.py` | Secreto en claro (api_key) |
| 789 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/americastestkitchen.py` | Secreto en claro (X-Algolia-API-Key) |
| 790 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/animeondemand.py` | Secreto en claro (password) |
| 791 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/animeondemand.py` | Secreto en claro (csrf_token) |
| 792 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/animeondemand.py` | Secreto en claro (X-CSRF-Token) |
| 793 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/anvato.py` | Secreto en claro (_API_KEY) |
| 794 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/anvato.py` | Secreto en claro (access_key) |
| 795 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/anvato.py` | Secreto en claro (access_key) |
| 796 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/anvato.py` | Secreto en claro (access_key) |
| 797 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/atresplayer.py` | Secreto en claro (password) |
| 798 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/atresplayer.py` | Secreto en claro (password) |
| 799 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/aws.py` | Secreto en claro (X-Api-Key) |
| 800 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/aws.py` | Secreto en claro (session_token) |
| 801 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/bandaichannel.py` | Secreto en claro (X-API-KEY) |
| 802 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/bbc.py` | Secreto en claro (password) |
| 803 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/bbc.py` | Secreto en claro (password) |
| 804 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/biqle.py` | Secreto en claro (access_token) |
| 805 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/biqle.py` | Secreto en claro (access_token) |
| 806 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/bitchute.py` | Secreto en claro (_TOKEN) |
| 807 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/bitchute.py` | Secreto en claro (csrfmiddlewaretoken) |
| 808 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/box.py` | Secreto en claro (request_token) |
| 809 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/box.py` | Secreto en claro (access_token) |
| 810 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/box.py` | Secreto en claro (X-Request-Token) |
| 811 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/box.py` | Secreto en claro (access_token) |
| 812 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/brightcove.py` | Secreto en claro (tve_token) |
| 813 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/brightcove.py` | Secreto en claro (tveToken) |
| 814 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/camtube.py` | Secreto en claro (token) |
| 815 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/canalplus.py` | Secreto en claro (secret) |
| 816 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/canvas.py` | Secreto en claro (token) |
| 817 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/canvas.py` | Secreto en claro (vrtPlayerToken) |
| 818 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/canvas.py` | Secreto en claro (_APIKEY) |
| 819 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/canvas.py` | Secreto en claro (password) |
| 820 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/canvas.py` | Secreto en claro (APIKey) |
| 821 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/canvas.py` | Secreto en claro (password) |
| 822 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/cbc.py` | Secreto en claro (_TOKEN_URL) |
| 823 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/cbc.py` | Secreto en claro (_API_KEY) |
| 824 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/cbc.py` | Secreto en claro (password) |
| 825 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/cbc.py` | Secreto en claro (apikey) |
| 826 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/cbc.py` | Secreto en claro (access_token) |
| 827 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/cbc.py` | Secreto en claro (access_token) |
| 828 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/cbc.py` | Secreto en claro (apikey) |
| 829 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/cbc.py` | Secreto en claro (X-Clearleap-DeviceToken) |
| 830 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/cbc.py` | Secreto en claro (self._device_token) |
| 831 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/cbc.py` | Secreto en claro (password) |
| 832 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/clyp.py` | Secreto en claro (token) |
| 833 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/clyp.py` | Secreto en claro (token) |
| 834 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/common.py` | Secreto en claro (password) |
| 835 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/common.py` | Secreto en claro (password_option) |
| 836 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/common.py` | Secreto en claro (password) |
| 837 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/common.py` | Secreto en claro (password) |
| 838 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/crunchyroll.py` | Secreto en claro (password) |
| 839 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/curiositystream.py` | Secreto en claro (password) |
| 840 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/curiositystream.py` | Secreto en claro (password) |
| 841 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/curiositystream.py` | Secreto en claro (self._auth_token) |
| 842 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/dailymotion.py` | Secreto en claro (token) |
| 843 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/dailymotion.py` | Secreto en claro (client_secret) |
| 844 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/dailymotion.py` | Secreto en claro (password) |
| 845 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/dailymotion.py` | Secreto en claro (password) |
| 846 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/dailymotion.py` | Secreto en claro (token) |
| 847 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/dailymotion.py` | Secreto en claro (password) |
| 848 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/dfb.py` | Secreto en claro (token_el) |
| 849 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/discovery.py` | Secreto en claro (access_token) |
| 850 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/discovery.py` | Secreto en claro (access_token) |
| 851 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/einthusan.py` | Secreto en claro (gorilla.csrf.Token) |
| 852 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/eitb.py` | Secreto en claro (token_data) |
| 853 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/eitb.py` | Secreto en claro (token) |
| 854 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/eroprofile.py` | Secreto en claro (password) |
| 855 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/facebook.py` | Secreto en claro (password) |
| 856 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/fc2.py` | Secreto en claro (password) |
| 857 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/fc2.py` | Secreto en claro (password) |
| 858 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/flickr.py` | Secreto en claro (secret) |
| 859 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/flickr.py` | Secreto en claro (api_key) |
| 860 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/flickr.py` | Secreto en claro (api_key) |
| 861 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/fourtube.py` | Secreto en claro (token_url) |
| 862 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/fourtube.py` | Secreto en claro (tokens) |
| 863 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/fox.py` | Secreto en claro (_API_KEY) |
| 864 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/fox.py` | Secreto en claro (X-Api-Key) |
| 865 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/fox.py` | Secreto en claro (self._access_token) |
| 866 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/frontendmasters.py` | Secreto en claro (password) |
| 867 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/funimation.py` | Secreto en claro (password) |
| 868 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/funimation.py` | Secreto en claro (password) |
| 869 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/funimation.py` | Secreto en claro (self._TOKEN) |
| 870 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/gaia.py` | Secreto en claro (password) |
| 871 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/gaia.py` | Secreto en claro (password) |
| 872 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/gdcvault.py` | Secreto en claro (password) |
| 873 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/gdcvault.py` | Secreto en claro (password) |
| 874 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/generic.py` | Secreto en claro (embed_token) |
| 875 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/generic.py` | Secreto en claro (embed_token) |
| 876 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/globo.py` | Secreto en claro (password) |
| 877 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/globo.py` | Secreto en claro (password) |
| 878 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/go.py` | Secreto en claro (token) |
| 879 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/hidive.py` | Secreto en claro (password) |
| 880 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/hidive.py` | Secreto en claro (Password) |
| 881 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/hotstar.py` | Secreto en claro (self._USER_TOKEN) |
| 882 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/hotstar.py` | Secreto en claro (X-HS-UserToken) |
| 883 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/hrti.py` | Secreto en claro (password) |
| 884 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/hrti.py` | Secreto en claro (password) |
| 885 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/hrti.py` | Secreto en claro (self._token) |
| 886 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/hrti.py` | Secreto en claro (TOKEN) |
| 887 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/imggaming.py` | Secreto en claro (_API_KEY) |
| 888 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/imggaming.py` | Secreto en claro (x-api-key) |
| 889 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/imggaming.py` | Secreto en claro (password) |
| 890 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/imggaming.py` | Secreto en claro (secret) |
| 891 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/indavideo.py` | Secreto en claro (token) |
| 892 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/indavideo.py` | Secreto en claro (token) |
| 893 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/instagram.py` | Secreto en claro (csrf_token) |
| 894 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/iqiyi.py` | Secreto en claro (password) |
| 895 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/iqiyi.py` | Secreto en claro (token) |
| 896 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/laola1tv.py` | Secreto en claro (token_doc) |
| 897 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/laola1tv.py` | Secreto en claro (token_url) |
| 898 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/laola1tv.py` | Secreto en claro (token_url) |
| 899 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/lecturio.py` | Secreto en claro (password) |
| 900 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/linkedin.py` | Secreto en claro (Csrf-Token) |
| 901 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/linkedin.py` | Secreto en claro (password) |
| 902 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/linkedin.py` | Secreto en claro (session_password) |
| 903 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/linuxacademy.py` | Secreto en claro (password) |
| 904 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/linuxacademy.py` | Secreto en claro (password) |
| 905 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/linuxacademy.py` | Secreto en claro (access_token) |
| 906 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/linuxacademy.py` | Secreto en claro (access_token) |
| 907 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/lynda.py` | Secreto en claro (_PASSWORD_URL) |
| 908 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/lynda.py` | Secreto en claro (password) |
| 909 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/lynda.py` | Secreto en claro (password_form) |
| 910 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/lynda.py` | Secreto en claro (password) |
| 911 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/manyvids.py` | Secreto en claro (mv_token) |
| 912 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/manyvids.py` | Secreto en claro (mvtoken) |
| 913 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/mediasite.py` | Secreto en claro (anti_forgery_token) |
| 914 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/medici.py` | Secreto en claro (X-CSRFToken) |
| 915 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/minds.py` | Secreto en claro (token) |
| 916 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/minds.py` | Secreto en claro (X-XSRF-TOKEN) |
| 917 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/mnet.py` | Secreto en claro (token) |
| 918 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/moevideo.py` | Secreto en claro (_API_KEY) |
| 919 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/nationalgeographic.py` | Secreto en claro (_API_KEY) |
| 920 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/nba.py` | Secreto en claro (accessToken) |
| 921 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/nbc.py` | Secreto en claro (token) |
| 922 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/nbc.py` | Secreto en claro (tokenized_url) |
| 923 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/nbc.py` | Secreto en claro (token) |
| 924 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/nbc.py` | Secreto en claro (media_token) |
| 925 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/nbc.py` | Secreto en claro (mediaToken) |
| 926 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/nexx.py` | Secreto en claro (secret) |
| 927 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/nexx.py` | Secreto en claro (secret) |
| 928 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/nexx.py` | Secreto en claro (request_token) |
| 929 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/nexx.py` | Secreto en claro (X-Request-Token) |
| 930 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/nhk.py` | Secreto en claro (apikey) |
| 931 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/niconico.py` | Secreto en claro (password) |
| 932 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/niconico.py` | Secreto en claro (password) |
| 933 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/niconico.py` | Secreto en claro (token) |
| 934 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/njpwworld.py` | Secreto en claro (password) |
| 935 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/npo.py` | Secreto en claro (token) |
| 936 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/npo.py` | Secreto en claro (_token) |
| 937 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/npo.py` | Secreto en claro (player_token) |
| 938 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/npo.py` | Secreto en claro (tokenId) |
| 939 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/npo.py` | Secreto en claro (token) |
| 940 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/npo.py` | Secreto en claro (token) |
| 941 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/npr.py` | Secreto en claro (apiKey) |
| 942 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/ooyala.py` | Secreto en claro (embed_token) |
| 943 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/ooyala.py` | Secreto en claro (embedToken) |
| 944 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/ooyala.py` | Secreto en claro (embed_token) |
| 945 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/packtpub.py` | Secreto en claro (password) |
| 946 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/packtpub.py` | Secreto en claro (self._TOKEN) |
| 947 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/packtpub.py` | Secreto en claro (password) |
| 948 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/patreon.py` | Secreto en claro (password) |
| 949 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/patreon.py` | Secreto en claro (password) |
| 950 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/performgroup.py` | Secreto en claro (auth_token) |
| 951 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/periscope.py` | Secreto en claro (token) |
| 952 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/piksel.py` | Secreto en claro (app_token) |
| 953 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/platzi.py` | Secreto en claro (password) |
| 954 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/platzi.py` | Secreto en claro (password) |
| 955 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/playplustv.py` | Secreto en claro (password) |
| 956 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/playplustv.py` | Secreto en claro (password) |
| 957 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/playplustv.py` | Secreto en claro (self._token) |
| 958 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/pluralsight.py` | Secreto en claro (password) |
| 959 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/pluralsight.py` | Secreto en claro (Password) |
| 960 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/pornhub.py` | Secreto en claro (password) |
| 961 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/pornhub.py` | Secreto en claro (password) |
| 962 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/pornotube.py` | Secreto en claro (token) |
| 963 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/prosiebensat1.py` | Secreto en claro (access_token) |
| 964 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/prosiebensat1.py` | Secreto en claro (client_token) |
| 965 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/prosiebensat1.py` | Secreto en claro (server_token) |
| 966 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/prosiebensat1.py` | Secreto en claro (client_token) |
| 967 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/prosiebensat1.py` | Secreto en claro (server_token) |
| 968 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/prosiebensat1.py` | Secreto en claro (access_token) |
| 969 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/prosiebensat1.py` | Secreto en claro (access_token) |
| 970 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/prosiebensat1.py` | Secreto en claro (_TOKEN) |
| 971 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/puls4.py` | Secreto en claro (_TOKEN) |
| 972 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/raywenderlich.py` | Secreto en claro (csrf_token) |
| 973 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/redbulltv.py` | Secreto en claro (token) |
| 974 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/redbulltv.py` | Secreto en claro (API-KEY) |
| 975 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/roosterteeth.py` | Secreto en claro (password) |
| 976 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/roosterteeth.py` | Secreto en claro (password) |
| 977 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/safari.py` | Secreto en claro (password) |
| 978 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/safari.py` | Secreto en claro (password) |
| 979 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/scrippsnetworks.py` | Secreto en claro (_AWS_API_KEY) |
| 980 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/scrippsnetworks.py` | Secreto en claro (token) |
| 981 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/scrippsnetworks.py` | Secreto en claro (WebIdentityToken) |
| 982 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/scte.py` | Secreto en claro (password) |
| 983 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/scte.py` | Secreto en claro (signInPassword) |
| 984 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/servus.py` | Secreto en claro (token) |
| 985 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/servus.py` | Secreto en claro (access_token) |
| 986 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/servus.py` | Secreto en claro (token_type) |
| 987 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/shahid.py` | Secreto en claro (_AWS_API_KEY) |
| 988 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/shahid.py` | Secreto en claro (access_key) |
| 989 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/shahid.py` | Secreto en claro (secret_key) |
| 990 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/shahid.py` | Secreto en claro (password) |
| 991 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/shahid.py` | Secreto en claro (password) |
| 992 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/shahid.py` | Secreto en claro (apiKey) |
| 993 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/sky.py` | Secreto en claro (embed_token) |
| 994 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/sky.py` | Secreto en claro (embed_token) |
| 995 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/skyit.py` | Secreto en claro (token) |
| 996 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/sonyliv.py` | Secreto en claro (self._TOKEN) |
| 997 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/soundcloud.py` | Secreto en claro (secret_token) |
| 998 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/soundcloud.py` | Secreto en claro (secret_token) |
| 999 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/soundcloud.py` | Secreto en claro (secret_token) |
| 1000 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/soundcloud.py` | Secreto en claro (secret_token) |
| 1001 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/soundcloud.py` | Secreto en claro (secret_token) |
| 1002 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/soundcloud.py` | Secreto en claro (token) |
| 1003 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/soundcloud.py` | Secreto en claro (token) |
| 1004 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/soundcloud.py` | Secreto en claro (token) |
| 1005 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/soundcloud.py` | Secreto en claro (playlistSecretToken) |
| 1006 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/soundcloud.py` | Secreto en claro (token) |
| 1007 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/spotify.py` | Secreto en claro (self._ACCESS_TOKEN) |
| 1008 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/srgssr.py` | Secreto en claro (token) |
| 1009 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/streamcz.py` | Secreto en claro (api_key) |
| 1010 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/stretchinternet.py` | Secreto en claro (token) |
| 1011 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/tdslifeway.py` | Secreto en claro (content_token) |
| 1012 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/teachable.py` | Secreto en claro (v1.upskillcourses.com) |
| 1013 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/teachable.py` | Secreto en claro (password) |
| 1014 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/teamcoco.py` | Secreto en claro (accessToken) |
| 1015 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/teamtreehouse.py` | Secreto en claro (password) |
| 1016 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/telewebion.py` | Secreto en claro (secure_token) |
| 1017 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/tennistv.py` | Secreto en claro (password) |
| 1018 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/tennistv.py` | Secreto en claro (Password) |
| 1019 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/tennistv.py` | Secreto en claro (self._session_token) |
| 1020 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/thisoldhouse.py` | Secreto en claro (api_key) |
| 1021 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/toutv.py` | Secreto en claro (password) |
| 1022 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/toutv.py` | Secreto en claro (self._access_token) |
| 1023 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/toutv.py` | Secreto en claro (ClientSecret) |
| 1024 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/toutv.py` | Secreto en claro (Password) |
| 1025 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/trunews.py` | Secreto en claro (api_key) |
| 1026 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/tubitv.py` | Secreto en claro (password) |
| 1027 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/tubitv.py` | Secreto en claro (password) |
| 1028 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/tumblr.py` | Secreto en claro (password) |
| 1029 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/turner.py` | Secreto en claro (custom_tokenizer_query) |
| 1030 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/turner.py` | Secreto en claro (token) |
| 1031 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/tver.py` | Secreto en claro (self._TOKEN) |
| 1032 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/tver.py` | Secreto en claro (token) |
| 1033 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/tvplayer.py` | Secreto en claro (token) |
| 1034 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/twentythreevideo.py` | Secreto en claro (token) |
| 1035 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/twitcasting.py` | Secreto en claro (video_password) |
| 1036 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/twitcasting.py` | Secreto en claro (password) |
| 1037 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/twitch.py` | Secreto en claro (VideoAccessToken_Clip) |
| 1038 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/twitch.py` | Secreto en claro (password) |
| 1039 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/twitch.py` | Secreto en claro (password) |
| 1040 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/twitch.py` | Secreto en claro (tfa_token) |
| 1041 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/twitch.py` | Secreto en claro (authy_token) |
| 1042 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/twitch.py` | Secreto en claro (access_token) |
| 1043 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/twitch.py` | Secreto en claro (access_token) |
| 1044 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/twitch.py` | Secreto en claro (token) |
| 1045 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/twitch.py` | Secreto en claro (token) |
| 1046 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/twitch.py` | Secreto en claro (token) |
| 1047 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/twitter.py` | Secreto en claro (self._GUEST_TOKEN) |
| 1048 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/udemy.py` | Secreto en claro (password) |
| 1049 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/udemy.py` | Secreto en claro (password) |
| 1050 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/viddler.py` | Secreto en claro (secret) |
| 1051 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/viddler.py` | Secreto en claro (secret) |
| 1052 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/videa.py` | Secreto en claro (_STATIC_SECRET) |
| 1053 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/vidio.py` | Secreto en claro (self._api_key) |
| 1054 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/vidio.py` | Secreto en claro (X-API-KEY) |
| 1055 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/vier.py` | Secreto en claro (password) |
| 1056 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/viewlift.py` | Secreto en claro (token) |
| 1057 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/viewlift.py` | Secreto en claro (password) |
| 1058 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/viewlift.py` | Secreto en claro (password) |
| 1059 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/viewlift.py` | Secreto en claro (token) |
| 1060 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/viki.py` | Secreto en claro (_APP_SECRET) |
| 1061 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/viki.py` | Secreto en claro (password) |
| 1062 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/viki.py` | Secreto en claro (password) |
| 1063 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/viki.py` | Secreto en claro (self._token) |
| 1064 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/vimeo.py` | Secreto en claro (password) |
| 1065 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/vimeo.py` | Secreto en claro (password) |
| 1066 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/vimeo.py` | Secreto en claro (token) |
| 1067 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/vimeo.py` | Secreto en claro (password) |
| 1068 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/vimeo.py` | Secreto en claro (password) |
| 1069 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/vimeo.py` | Secreto en claro (token) |
| 1070 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/vimeo.py` | Secreto en claro (videopassword) |
| 1071 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/vimeo.py` | Secreto en claro (videopassword) |
| 1072 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/vimeo.py` | Secreto en claro (password) |
| 1073 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/vimeo.py` | Secreto en claro (password) |
| 1074 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/viu.py` | Secreto en claro (self._auth_token) |
| 1075 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/vk.py` | Secreto en claro (password) |
| 1076 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/vlive.py` | Secreto en claro (password) |
| 1077 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/vlive.py` | Secreto en claro (pwd) |
| 1078 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/vrv.py` | Secreto en claro (password) |
| 1079 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/vrv.py` | Secreto en claro (token_credentials) |
| 1080 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/vrv.py` | Secreto en claro (password) |
| 1081 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/vrv.py` | Secreto en claro (self._TOKEN) |
| 1082 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/vrv.py` | Secreto en claro (self._TOKEN_SECRET) |
| 1083 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/vtm.py` | Secreto en claro (x-api-key) |
| 1084 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/watchbox.py` | Secreto en claro (apikey) |
| 1085 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/youku.py` | Secreto en claro (videopassword) |
| 1086 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/youku.py` | Secreto en claro (video_password) |
| 1087 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/youtube.py` | Secreto en claro (password) |
| 1088 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/youtube.py` | Secreto en claro (ctoken) |
| 1089 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/youtube.py` | Secreto en claro (identity_token) |
| 1090 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/zattoo.py` | Secreto en claro (password) |
| 1091 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/zattoo.py` | Secreto en claro (password) |
| 1092 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/zattoo.py` | Secreto en claro (app_token) |
| 1093 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/zattoo.py` | Secreto en claro (client_app_token) |
| 1094 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/zhihu.py` | Secreto en claro (url_token) |
| 1095 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/zoom.py` | Secreto en claro (password) |
| 1096 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/zoom.py` | Secreto en claro (passwd) |
| 1097 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/extractor/zype.py` | Secreto en claro (api_key) |
| 1098 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/socks.py` | Secreto en claro (password) |
| 1099 | high | M3-CRED-002 | M3 | `/usr/lib/python3/dist-packages/youtube_dl/socks.py` | Secreto en claro (password) |
| 1100 | high | M3-CRED-002 | M3 | `/usr/share/doc/netplan/examples/dhcp_wired8021x.yaml` | Secreto en claro (password) |
| 1101 | high | M3-CRED-002 | M3 | `/usr/share/doc/netplan/examples/modem.yaml` | Secreto en claro (password) |
| 1102 | high | M3-CRED-002 | M3 | `/usr/share/doc/netplan/examples/wpa_enterprise.yaml` | Secreto en claro (password) |
| 1103 | high | M3-CRED-002 | M3 | `/usr/share/doc/netplan/examples/wpa_enterprise.yaml` | Secreto en claro (client-key-password) |
| 1104 | high | M3-CRED-002 | M3 | `/usr/share/doc/python3-yaml/examples/yaml-highlight/yaml_hl.py` | Secreto en claro (tokens) |
| 1105 | high | M3-CRED-002 | M3 | `/usr/share/doc/wpasupplicant/examples/ieee8021x.conf` | Secreto en claro (password) |
| 1106 | high | M3-CRED-002 | M3 | `/usr/share/doc/wpasupplicant/examples/wpa-psk-tkip.conf` | Secreto en claro (psk) |
| 1107 | high | M3-CRED-002 | M3 | `/usr/share/doc/wpasupplicant/examples/wpa2-eap-ccmp.conf` | Secreto en claro (private_key_passwd) |
| 1108 | high | M3-CRED-002 | M3 | `/usr/share/doc/wpasupplicant/examples/wpa_supplicant.conf` | Secreto en claro (psk) |
| 1109 | high | M3-CRED-002 | M3 | `/usr/share/doc/wpasupplicant/examples/wpa_supplicant.conf` | Secreto en claro (psk) |
| 1110 | high | M3-CRED-002 | M3 | `/usr/share/doc/wpasupplicant/examples/wpa_supplicant.conf` | Secreto en claro (psk) |
| 1111 | high | M3-CRED-002 | M3 | `/usr/share/doc/wpasupplicant/examples/wpa_supplicant.conf` | Secreto en claro (private_key_passwd) |
| 1112 | high | M3-CRED-002 | M3 | `/usr/share/doc/wpasupplicant/examples/wpa_supplicant.conf` | Secreto en claro (password) |
| 1113 | high | M3-CRED-002 | M3 | `/usr/share/doc/wpasupplicant/examples/wpa_supplicant.conf` | Secreto en claro (password) |
| 1114 | high | M3-CRED-002 | M3 | `/usr/share/doc/wpasupplicant/examples/wpa_supplicant.conf` | Secreto en claro (password) |
| 1115 | high | M3-CRED-002 | M3 | `/usr/share/doc/wpasupplicant/examples/wpa_supplicant.conf` | Secreto en claro (private_key2_passwd) |
| 1116 | high | M3-CRED-002 | M3 | `/usr/share/doc/wpasupplicant/examples/wpa_supplicant.conf` | Secreto en claro (psk) |
| 1117 | high | M3-CRED-002 | M3 | `/usr/share/doc/wpasupplicant/examples/wpa_supplicant.conf` | Secreto en claro (psk) |
| 1118 | high | M3-CRED-002 | M3 | `/usr/share/grilo-plugins/grl-lua-factory/grl-acoustid.lua` | Secreto en claro (acoustid.api_key) |
| 1119 | high | M3-CRED-002 | M3 | `/usr/share/grilo-plugins/grl-lua-factory/grl-guardianvideos.lua` | Secreto en claro (api-key) |
| 1120 | high | M3-CRED-002 | M3 | `/usr/share/grilo-plugins/grl-lua-factory/grl-guardianvideos.lua` | Secreto en claro (self.api_key) |
| 1121 | high | M3-CRED-002 | M3 | `/usr/share/grilo-plugins/grl-lua-factory/grl-theaudiodb-cover.lua` | Secreto en claro (theaudiodb.api_key) |
| 1122 | high | M3-CRED-002 | M3 | `/var/lib/dpkg/info/libnss-systemd:arm64.postinst` | Secreto en claro (passwd) |
| 1123 | high | M3-CRED-002 | M3 | `/var/log/bootstrap.log` | Secreto en claro (base-passwd) |
| 1124 | high | M3-KEY-001 | M3 | `/etc/ssh/ssh_host_ecdsa_key` | Clave privada embebida (OPENSSH PRIVATE KEY) |
| 1125 | high | M3-KEY-001 | M3 | `/etc/ssh/ssh_host_ed25519_key` | Clave privada embebida (OPENSSH PRIVATE KEY) |
| 1126 | high | M3-KEY-001 | M3 | `/etc/ssh/ssh_host_rsa_key` | Clave privada embebida (OPENSSH PRIVATE KEY) |
| 1127 | high | M3-KEY-001 | M3 | `/usr/bin/ssh` | Clave privada embebida (OPENSSH PRIVATE KEY) |
| 1128 | high | M3-KEY-001 | M3 | `/usr/bin/ssh-add` | Clave privada embebida (OPENSSH PRIVATE KEY) |
| 1129 | high | M3-KEY-001 | M3 | `/usr/bin/ssh-keygen` | Clave privada embebida (OPENSSH PRIVATE KEY) |
| 1130 | high | M3-KEY-001 | M3 | `/usr/lib/NetworkManager/nm-initrd-generator` | Clave privada embebida (DSA PRIVATE KEY, ENCRYPTED PRIVATE KEY, PRIVATE KEY, RSA PRIVATE KEY, TSS2 PRIVATE KEY) |
| 1131 | high | M3-KEY-001 | M3 | `/usr/lib/aarch64-linux-gnu/libgnutls.so.30.31.0` | Clave privada embebida (DSA PRIVATE KEY, EC PRIVATE KEY, PRIVATE KEY, RSA PRIVATE KEY) |
| 1132 | high | M3-KEY-001 | M3 | `/usr/lib/aarch64-linux-gnu/libnm.so.0.1.0` | Clave privada embebida (DSA PRIVATE KEY, ENCRYPTED PRIVATE KEY, PRIVATE KEY, RSA PRIVATE KEY, TSS2 PRIVATE KEY) |
| 1133 | high | M3-KEY-001 | M3 | `/usr/lib/aarch64-linux-gnu/libssh.so.4.8.7` | Clave privada embebida (OPENSSH PRIVATE KEY) |
| 1134 | high | M3-KEY-001 | M3 | `/usr/lib/file/magic.mgc` | Clave privada embebida (OPENSSH PRIVATE KEY) |
| 1135 | high | M3-KEY-001 | M3 | `/usr/lib/openssh/ssh-keysign` | Clave privada embebida (OPENSSH PRIVATE KEY) |
| 1136 | high | M3-KEY-001 | M3 | `/usr/lib/python3/dist-packages/Cryptodome/SelfTest/Cipher/__pycache__/test_pkcs1_15.cpython-310.pyc` | Clave privada embebida (RSA PRIVATE KEY) |
| 1137 | high | M3-KEY-001 | M3 | `/usr/lib/python3/dist-packages/Cryptodome/SelfTest/Cipher/test_pkcs1_15.py` | Clave privada embebida (RSA PRIVATE KEY) |
| 1138 | high | M3-KEY-001 | M3 | `/usr/lib/python3/dist-packages/Cryptodome/SelfTest/PublicKey/__pycache__/test_import_ECC.cpython-310.pyc` | Clave privada embebida (EC PRIVATE KEY) |
| 1139 | high | M3-KEY-001 | M3 | `/usr/lib/python3/dist-packages/Cryptodome/SelfTest/PublicKey/test_import_ECC.py` | Clave privada embebida (EC PRIVATE KEY) |
| 1140 | high | M3-KEY-001 | M3 | `/usr/lib/python3/dist-packages/Cryptodome/SelfTest/Signature/__pycache__/test_pkcs1_15.cpython-310.pyc` | Clave privada embebida (RSA PRIVATE KEY) |
| 1141 | high | M3-KEY-001 | M3 | `/usr/lib/python3/dist-packages/Cryptodome/SelfTest/Signature/__pycache__/test_pss.cpython-310.pyc` | Clave privada embebida (RSA PRIVATE KEY) |
| 1142 | high | M3-KEY-001 | M3 | `/usr/lib/python3/dist-packages/Cryptodome/SelfTest/Signature/test_pkcs1_15.py` | Clave privada embebida (RSA PRIVATE KEY) |
| 1143 | high | M3-KEY-001 | M3 | `/usr/lib/python3/dist-packages/Cryptodome/SelfTest/Signature/test_pss.py` | Clave privada embebida (RSA PRIVATE KEY) |
| 1144 | high | M3-KEY-001 | M3 | `/usr/lib/python3/dist-packages/cryptography/hazmat/primitives/serialization/__pycache__/ssh.cpython-310.pyc` | Clave privada embebida (OPENSSH PRIVATE KEY) |
| 1145 | high | M3-KEY-001 | M3 | `/usr/lib/python3/dist-packages/cryptography/hazmat/primitives/serialization/ssh.py` | Clave privada embebida (OPENSSH PRIVATE KEY) |
| 1146 | high | M3-KEY-001 | M3 | `/usr/sbin/NetworkManager` | Clave privada embebida (DSA PRIVATE KEY, ENCRYPTED PRIVATE KEY, PRIVATE KEY, RSA PRIVATE KEY, TSS2 PRIVATE KEY) |
| 1147 | high | M3-KEY-001 | M3 | `/usr/sbin/sshd` | Clave privada embebida (OPENSSH PRIVATE KEY) |
| 1148 | high | M3-KEY-001 | M3 | `/usr/sbin/wpa_supplicant` | Clave privada embebida (TSS2 PRIVATE KEY) |
| 1149 | high | M3-PERM-002 | M3 | `/etc/chatscripts` | Directorio escribible por todos |
| 1150 | high | M3-PERM-002 | M3 | `/etc/chatscripts/gprs` | Fichero escribible por todos |
| 1151 | high | M3-PERM-002 | M3 | `/etc/chatscripts/pap` | Fichero escribible por todos |
| 1152 | high | M3-PERM-002 | M3 | `/etc/chatscripts/provider` | Fichero escribible por todos |
| 1153 | high | M3-PERM-002 | M3 | `/etc/polkit-1/localauthority` | Directorio escribible por todos |
| 1154 | high | M3-PERM-002 | M3 | `/etc/polkit-1/localauthority/10-vendor.d` | Directorio escribible por todos |
| 1155 | high | M3-PERM-002 | M3 | `/etc/polkit-1/localauthority/20-org.d` | Directorio escribible por todos |
| 1156 | high | M3-PERM-002 | M3 | `/etc/polkit-1/localauthority/30-site.d` | Directorio escribible por todos |
| 1157 | high | M3-PERM-002 | M3 | `/etc/polkit-1/localauthority/50-local.d` | Directorio escribible por todos |
| 1158 | high | M3-PERM-002 | M3 | `/etc/polkit-1/localauthority/90-mandatory.d` | Directorio escribible por todos |
| 1159 | high | M3-PERM-002 | M3 | `/etc/ppp/peers` | Directorio escribible por todos |
| 1160 | high | M3-PERM-002 | M3 | `/etc/ppp/peers/provider` | Fichero escribible por todos |
| 1161 | high | M3-PERM-002 | M3 | `/etc/ssl/private` | Directorio escribible por todos |
| 1162 | high | M3-PERM-002 | M3 | `/root` | Directorio escribible por todos |
| 1163 | high | M3-PERM-002 | M3 | `/root/.bash_history` | Fichero escribible por todos |
| 1164 | high | M3-PERM-002 | M3 | `/root/.bashrc` | Fichero escribible por todos |
| 1165 | medium | M3-KEY-001 | M3 | `/usr/lib/aarch64-linux-gnu/libgio-2.0.a` | Clave privada embebida (ENCRYPTED PRIVATE KEY) |
| 1166 | medium | M3-KEY-001 | M3 | `/usr/lib/aarch64-linux-gnu/libgio-2.0.so.0.7200.4` | Clave privada embebida (ENCRYPTED PRIVATE KEY) |
| 1167 | medium | M3-KEY-001 | M3 | `/usr/lib/aarch64-linux-gnu/libssh-gcrypt.so.4.8.7` | Clave privada embebida (DSA PRIVATE KEY, EC PRIVATE KEY, OPENSSH PRIVATE KEY, RSA PRIVATE KEY) |
| 1168 | medium | M3-KEY-001 | M3 | `/usr/lib/arm-linux-gnueabihf/libgio-2.0.a` | Clave privada embebida (ENCRYPTED PRIVATE KEY) |
| 1169 | medium | M3-KEY-001 | M3 | `/usr/lib/arm-linux-gnueabihf/libgio-2.0.so.0.7200.4` | Clave privada embebida (ENCRYPTED PRIVATE KEY) |
| 1170 | medium | M3-KEY-001 | M3 | `/usr/lib/python3/dist-packages/Cryptodome/SelfTest/PublicKey/__pycache__/test_import_DSA.cpython-310.pyc` | Clave privada embebida (DSA PRIVATE KEY, ENCRYPTED PRIVATE KEY, PRIVATE KEY) |
| 1171 | medium | M3-KEY-001 | M3 | `/usr/lib/python3/dist-packages/Cryptodome/SelfTest/PublicKey/__pycache__/test_import_RSA.cpython-310.pyc` | Clave privada embebida (ENCRYPTED PRIVATE KEY, PRIVATE KEY, RSA PRIVATE KEY) |
| 1172 | medium | M3-KEY-001 | M3 | `/usr/lib/python3/dist-packages/Cryptodome/SelfTest/PublicKey/test_import_DSA.py` | Clave privada embebida (DSA PRIVATE KEY, ENCRYPTED PRIVATE KEY, PRIVATE KEY) |
| 1173 | medium | M3-KEY-001 | M3 | `/usr/lib/python3/dist-packages/Cryptodome/SelfTest/PublicKey/test_import_RSA.py` | Clave privada embebida (ENCRYPTED PRIVATE KEY, PRIVATE KEY, RSA PRIVATE KEY) |
| 1174 | medium | M3-PERM-001 | M3 | `/usr/lib/openssh/ssh-keysign` | Binario setuid: ssh-keysign |
| 1175 | medium | M3-PERM-001 | M3 | `/usr/lib/snapd/snap-confine` | Binario setuid: snap-confine |
| 1176 | medium | M3-PERM-002 | M3 | `/emuelec` | Directorio escribible por todos |
| 1177 | medium | M3-PERM-002 | M3 | `/emuelec/configs` | Directorio escribible por todos |
| 1178 | medium | M3-PERM-002 | M3 | `/emuelec/configs/gptokeyb` | Directorio escribible por todos |
| 1179 | medium | M3-PERM-002 | M3 | `/emuelec/configs/gptokeyb/default.gptk` | Fichero escribible por todos |
| 1180 | medium | M3-PERM-002 | M3 | `/emuelec/configs/gptokeyb/solarus-run.gptk` | Fichero escribible por todos |
| 1181 | medium | M3-PERM-002 | M3 | `/emuelec/saturn` | Directorio escribible por todos |
| 1182 | medium | M3-PERM-002 | M3 | `/emuelec/saturn/input.cfg` | Fichero escribible por todos |
| 1183 | medium | M3-PERM-002 | M3 | `/mnt` | Directorio escribible por todos |
| 1184 | medium | M3-PERM-002 | M3 | `/mnt/mod/ctrl/RA_launch.sh` | Fichero escribible por todos |
| 1185 | medium | M3-PERM-002 | M3 | `/mnt/mod/ctrl/apps` | Fichero escribible por todos |
| 1186 | medium | M3-PERM-002 | M3 | `/mnt/mod/ctrl/autocore.sh` | Fichero escribible por todos |
| 1187 | medium | M3-PERM-002 | M3 | `/mnt/mod/ctrl/autostart` | Fichero escribible por todos |
| 1188 | medium | M3-PERM-002 | M3 | `/mnt/mod/ctrl/bezels.sh` | Fichero escribible por todos |
| 1189 | medium | M3-PERM-002 | M3 | `/mnt/mod/ctrl/configs` | Directorio escribible por todos |
| 1190 | medium | M3-PERM-002 | M3 | `/mnt/mod/ctrl/joy` | Fichero escribible por todos |
| 1191 | medium | M3-PERM-002 | M3 | `/mnt/mod/ctrl/joyguid` | Fichero escribible por todos |
| 1192 | medium | M3-PERM-002 | M3 | `/mnt/mod/ctrl/lastgame` | Fichero escribible por todos |
| 1193 | medium | M3-PERM-002 | M3 | `/mnt/mod/ctrl/load` | Fichero escribible por todos |
| 1194 | medium | M3-PERM-002 | M3 | `/mnt/mod/ctrl/ndscheat` | Fichero escribible por todos |
| 1195 | medium | M3-PERM-002 | M3 | `/mnt/mod/ctrl/printstr` | Fichero escribible por todos |
| 1196 | medium | M3-PERM-002 | M3 | `/mnt/mod/ctrl/pwr_new.sh` | Fichero escribible por todos |
| 1197 | medium | M3-PERM-002 | M3 | `/mnt/mod/ctrl/random.sh` | Fichero escribible por todos |
| 1198 | medium | M3-PERM-002 | M3 | `/mnt/mod/ctrl/res` | Directorio escribible por todos |
| 1199 | medium | M3-PERM-002 | M3 | `/mnt/mod/ctrl/shaders.sh` | Fichero escribible por todos |
| 1200 | medium | M3-PERM-002 | M3 | `/mnt/mod/ctrl/spy` | Fichero escribible por todos |
| 1201 | medium | M3-PERM-002 | M3 | `/mnt/mod/ctrl/sw` | Fichero escribible por todos |
| 1202 | medium | M3-PERM-002 | M3 | `/mnt/mod/ctrl/tips` | Fichero escribible por todos |
| 1203 | medium | M3-PERM-002 | M3 | `/mnt/mod/ctrl/unzip` | Fichero escribible por todos |
| 1204 | medium | M3-PERM-002 | M3 | `/mnt/mod/ctrl/volumeCtrl.dge` | Fichero escribible por todos |
| 1205 | medium | M3-PERM-002 | M3 | `/mnt/mod/ctrl/zip` | Fichero escribible por todos |
| 1206 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod` | Directorio escribible por todos |
| 1207 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/__pycache__` | Directorio escribible por todos |
| 1208 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/__pycache__/graphic.cpython-310.pyc` | Fichero escribible por todos |
| 1209 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/__pycache__/input.cpython-310.pyc` | Fichero escribible por todos |
| 1210 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/__pycache__/language.cpython-310.pyc` | Fichero escribible por todos |
| 1211 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/__pycache__/main.cpython-310.pyc` | Fichero escribible por todos |
| 1212 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/__pycache__/update.cpython-310.pyc` | Fichero escribible por todos |
| 1213 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/data` | Directorio escribible por todos |
| 1214 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/data/35.dep` | Fichero escribible por todos |
| 1215 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/data/Roms.dep` | Fichero escribible por todos |
| 1216 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/data/apps.dep` | Fichero escribible por todos |
| 1217 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/data/hdmi.dep` | Fichero escribible por todos |
| 1218 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/data/mnt.dep` | Fichero escribible por todos |
| 1219 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/data/psp.dep` | Fichero escribible por todos |
| 1220 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/data/shader.dep` | Fichero escribible por todos |
| 1221 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/data/usr.dep` | Fichero escribible por todos |
| 1222 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/graphic.py` | Fichero escribible por todos |
| 1223 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/input.py` | Fichero escribible por todos |
| 1224 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/lang` | Directorio escribible por todos |
| 1225 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/lang/de_DE.json` | Fichero escribible por todos |
| 1226 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/lang/en_US.json` | Fichero escribible por todos |
| 1227 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/lang/es_LA.json` | Fichero escribible por todos |
| 1228 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/lang/fr_FR.json` | Fichero escribible por todos |
| 1229 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/lang/ja_JP.json` | Fichero escribible por todos |
| 1230 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/lang/ko_KR.json` | Fichero escribible por todos |
| 1231 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/lang/pt_BR.json` | Fichero escribible por todos |
| 1232 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/lang/ru_RU.json` | Fichero escribible por todos |
| 1233 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/lang/zh_CN.json` | Fichero escribible por todos |
| 1234 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/lang/zh_TW.json` | Fichero escribible por todos |
| 1235 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/language.py` | Fichero escribible por todos |
| 1236 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/main.py` | Fichero escribible por todos |
| 1237 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/res` | Directorio escribible por todos |
| 1238 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/res/0` | Fichero escribible por todos |
| 1239 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/res/1` | Fichero escribible por todos |
| 1240 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/res/1.png` | Fichero escribible por todos |
| 1241 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/res/2` | Fichero escribible por todos |
| 1242 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/res/2.png` | Fichero escribible por todos |
| 1243 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/res/3` | Fichero escribible por todos |
| 1244 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/res/4` | Fichero escribible por todos |
| 1245 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/res/5` | Fichero escribible por todos |
| 1246 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/res/6` | Fichero escribible por todos |
| 1247 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/res/7` | Fichero escribible por todos |
| 1248 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/res/8` | Fichero escribible por todos |
| 1249 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/res/9` | Fichero escribible por todos |
| 1250 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/res/bootlogo.bmp` | Fichero escribible por todos |
| 1251 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/res/bootlogo_28.bmp` | Fichero escribible por todos |
| 1252 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/res/error.wav` | Fichero escribible por todos |
| 1253 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/res/install.png` | Fichero escribible por todos |
| 1254 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/res/sound.wav` | Fichero escribible por todos |
| 1255 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/res/unzip` | Fichero escribible por todos |
| 1256 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/sdl2.zip` | Fichero escribible por todos |
| 1257 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/mod/update.py` | Fichero escribible por todos |
| 1258 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/update.log` | Fichero escribible por todos |
| 1259 | medium | M3-PERM-002 | M3 | `/mnt/mod/update/update.sh` | Fichero escribible por todos |
| 1260 | medium | M3-SVC-001 | M3 | `/etc/init.d/ssh` | Servicio remoto en el arranque: sshd |
| 1261 | low | M3-KEY-001 | M3 | `/usr/share/doc/libio-socket-ssl-perl/examples/simulate_proxy.pl` | Clave privada embebida (PRIVATE KEY) |
| 1262 | low | M3-KEY-001 | M3 | `/usr/share/doc/libnet-ssleay-perl/examples/server_key.pem` | Clave privada embebida (RSA PRIVATE KEY) |
| 1263 | low | M3-PERM-001 | M3 | `/usr/bin/fusermount3` | Binario setuid: fusermount3 |
| 1264 | low | M3-PERM-001 | M3 | `/usr/bin/ssh-agent` | Binario setgid: ssh-agent |
| 1265 | low | M3-PERM-001 | M3 | `/usr/bin/write.ul` | Binario setgid: write.ul |
| 1266 | info | M3-PERM-002 | M3 | `/` | Más rutas escribibles por todos |

### 1. [HIGH] Secreto en claro (wpa_passphrase)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/etc/hostapd/hostapd.conf`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 17: wpa_passphrase = 12****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 2. [HIGH] Secreto en claro (secret)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/etc/ssl/openssl.cnf`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 351: secret = pa******** (10 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 3. [HIGH] Secreto en claro (line_tokens)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/aarch64-linux-gnu/gobject-introspection/giscanner/ccompiler.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 394: line_tokens = li******** (12 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 4. [HIGH] Secreto en claro (tokens)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/aarch64-linux-gnu/gobject-introspection/giscanner/docwriter.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 469: tokens = se******** (24 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 5. [HIGH] Secreto en claro (pwd)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/cgi.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 930: pwd = os******** (11 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 6. [HIGH] Secreto en claro (tokenize.NEWLINE)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/cgitb.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 84: tokenize.NEWLINE = br*** (5 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 7. [HIGH] Secreto en claro (lasttoken)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/cgitb.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 98: lasttoken = to*** (5 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 8. [HIGH] Secreto en claro (self.password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/distutils/command/register.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 74: self.password = co***** (7 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 9. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/distutils/command/register.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 117: password = se**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 10. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/distutils/command/register.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 132: password = se******** (13 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 11. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/distutils/command/register.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 158: password = ge******** (16 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 12. [HIGH] Secreto en claro (self.distribution.password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/distutils/command/register.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 175: self.distribution.password = pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 13. [HIGH] Secreto en claro (password_mgr)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/distutils/command/register.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 286: password_mgr = au*** (5 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 14. [HIGH] Secreto en claro (self.password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/distutils/command/upload.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 59: self.password = co***** (7 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 15. [HIGH] Secreto en claro (self.password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/distutils/command/upload.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 66: self.password = se******** (26 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 16. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/distutils/config.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 105: password = co******** (17 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 17. [HIGH] Secreto en claro (TOKEN_ENDS)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/email/_header_value_parser.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 91: TOKEN_ENDS = TS******* (9 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 18. [HIGH] Secreto en claro (token_type)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/email/_header_value_parser.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 194: token_type = un******** (12 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 19. [HIGH] Secreto en claro (token_type)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/email/_header_value_parser.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 198: token_type = ph**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 20. [HIGH] Secreto en claro (token_type)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/email/_header_value_parser.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 201: token_type = wo** (4 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 21. [HIGH] Secreto en claro (token_type)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/email/_header_value_parser.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 205: token_type = cf** (4 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 22. [HIGH] Secreto en claro (token_type)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/email/_header_value_parser.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 209: token_type = at** (4 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 23. [HIGH] Secreto en claro (token_type)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/email/_header_value_parser.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 213: token_type = to*** (5 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 24. [HIGH] Secreto en claro (token_type)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/email/_header_value_parser.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 218: token_type = en******** (12 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 25. [HIGH] Secreto en claro (token_type)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/email/_header_value_parser.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 226: token_type = qu******** (13 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 26. [HIGH] Secreto en claro (token_type)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/email/_header_value_parser.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 253: token_type = ba******** (18 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 27. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/email/generator.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 378: token = ra******** (29 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 28. [HIGH] Secreto en claro (passwd)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/ftplib.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 411: passwd = pa**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 29. [HIGH] Secreto en claro (passwd)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/ftplib.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 950: passwd = ac** (4 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 30. [HIGH] Secreto en claro (passwd)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/ftplib.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 959: passwd = ne******** (29 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 31. [HIGH] Secreto en claro (cache_token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/functools.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 830: cache_token = cu******** (13 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 32. [HIGH] Secreto en claro (_token_pattern)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/gettext.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 73: _token_pattern = re******** (12 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 33. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/hashlib.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 214: password = pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 34. [HIGH] Secreto en claro (HEADER_TOKEN_RE)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/http/cookiejar.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 345: HEADER_TOKEN_RE = re******** (12 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 35. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/http/cookiejar.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 366: token = 1***** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 36. [HIGH] Secreto en claro (self.password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/imaplib.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 622: self.password = us** (4 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 37. [HIGH] Secreto en claro (PASSWD)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/imaplib.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 1571: PASSWD = ge******** (16 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 38. [HIGH] Secreto en claro (tokens)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/inspect.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 1105: tokens = to******** (46 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 39. [HIGH] Secreto en claro (token_stream)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/inspect.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 2066: token_stream = to******** (28 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 40. [HIGH] Secreto en claro (ERRORTOKEN)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/inspect.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 2075: ERRORTOKEN = to******** (16 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 41. [HIGH] Secreto en claro (node_token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/lib2to3/btm_matcher.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 112: node_token = cu******** (22 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 42. [HIGH] Secreto en claro (node_token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/lib2to3/btm_matcher.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 114: node_token = cu******** (21 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 43. [HIGH] Secreto en claro (tokens)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/lib2to3/btm_utils.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 9: tokens = gr******** (13 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 44. [HIGH] Secreto en claro (token_labels)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/lib2to3/btm_utils.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 10: token_labels = to*** (5 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 45. [HIGH] Secreto en claro (tokens)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/lib2to3/patcomp.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 31: tokens = to******** (53 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 46. [HIGH] Secreto en claro (TOKEN)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/lib2to3/patcomp.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 182: TOKEN = No*** (5 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 47. [HIGH] Secreto en claro (tokens)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/lib2to3/pgen2/driver.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 88: tokens = to******** (41 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 48. [HIGH] Secreto en claro (tokens)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/lib2to3/pgen2/driver.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 102: tokens = to******** (52 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 49. [HIGH] Secreto en claro (itoken)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/lib2to3/pgen2/pgen.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 99: itoken = gr******** (20 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 50. [HIGH] Secreto en claro (tokeneater)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/lib2to3/pgen2/tokenize.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 23: tokeneater = pr******** (11 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 51. [HIGH] Secreto en claro (Token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/lib2to3/pgen2/tokenize.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 100: Token = Ig**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 52. [HIGH] Secreto en claro (PseudoToken)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/lib2to3/pgen2/tokenize.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 108: PseudoToken = Wh******** (10 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 53. [HIGH] Secreto en claro (tokeneater)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/lib2to3/pgen2/tokenize.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 148: tokeneater = pr******** (12 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 54. [HIGH] Secreto en claro (comment_token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/lib2to3/pgen2/tokenize.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 408: comment_token = li******** (18 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 55. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/lib2to3/pgen2/tokenize.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 478: token = li******** (15 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 56. [HIGH] Secreto en claro (tokens)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/lib2to3/refactor.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 644: tokens = to******** (45 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 57. [HIGH] Secreto en claro (self.password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/logging/handlers.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 1027: self.password = cr******** (11 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 58. [HIGH] Secreto en claro (authkey)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/multiprocessing/connection.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 439: authkey = No**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 59. [HIGH] Secreto en claro (self._authkey)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/multiprocessing/connection.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 453: self._authkey = au***** (7 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 60. [HIGH] Secreto en claro (authkey)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/multiprocessing/connection.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 493: authkey = No**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 61. [HIGH] Secreto en claro (self.authkey)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/multiprocessing/managers.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 152: self.authkey = pr******** (37 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 62. [HIGH] Secreto en claro (authkey)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/multiprocessing/managers.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 502: authkey = pr******** (33 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 63. [HIGH] Secreto en claro (self._authkey)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/multiprocessing/managers.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 504: self._authkey = pr******** (37 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 64. [HIGH] Secreto en claro (authkey)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/multiprocessing/managers.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 531: authkey = se******** (14 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 65. [HIGH] Secreto en claro (authkey)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/multiprocessing/managers.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 606: authkey = se******** (14 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 66. [HIGH] Secreto en claro (authkey)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/multiprocessing/managers.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 626: authkey = se******** (14 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 67. [HIGH] Secreto en claro (authkey)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/multiprocessing/managers.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 636: authkey = se******** (14 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 68. [HIGH] Secreto en claro (authkey)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/multiprocessing/managers.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 666: authkey = au****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 69. [HIGH] Secreto en claro (authkey)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/multiprocessing/managers.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 726: authkey = se******** (13 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 70. [HIGH] Secreto en claro (authkey)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/multiprocessing/managers.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 728: authkey = se******** (14 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 71. [HIGH] Secreto en claro (authkey)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/multiprocessing/resource_sharer.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 86: authkey = pr******** (34 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 72. [HIGH] Secreto en claro (authkey)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/multiprocessing/resource_sharer.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 96: authkey = pr******** (34 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 73. [HIGH] Secreto en claro (authkey)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/multiprocessing/resource_sharer.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 126: authkey = pr******** (34 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 74. [HIGH] Secreto en claro (authkey)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/multiprocessing/spawn.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 157: authkey = pr******** (33 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 75. [HIGH] Secreto en claro (.authkey)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/multiprocessing/spawn.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 210: .authkey = da*** (5 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 76. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/netrc.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 112: password = le******** (17 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 77. [HIGH] Secreto en claro (tokens)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/nntplib.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 210: tokens = li******** (11 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 78. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/nntplib.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 227: token = to******** (14 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 79. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/nntplib.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 319: password = pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 80. [HIGH] Secreto en claro (tokens)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/nntplib.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 589: tokens = li******** (12 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 81. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/nntplib.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 951: password = au***** (7 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 82. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/plistlib.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 527: token = se******** (19 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 83. [HIGH] Secreto en claro (tokenL)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/plistlib.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 528: tokenL = to*** (5 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 84. [HIGH] Secreto en claro (self.token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/shlex.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 167: self.token = ne****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 85. [HIGH] Secreto en claro (self.token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/shlex.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 170: self.token = ne****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 86. [HIGH] Secreto en claro (self.token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/shlex.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 174: self.token = ne****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 87. [HIGH] Secreto en claro (self.token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/shlex.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 177: self.token = ne****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 88. [HIGH] Secreto en claro (self.token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/shlex.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 180: self.token = ne****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 89. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/shlex.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 300: token = se******** (16 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 90. [HIGH] Secreto en claro (self.password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/smtplib.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 735: self.password = us** (4 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 91. [HIGH] Secreto en claro (tokens)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/test/support/__init__.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 2096: tokens = ob***** (7 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 92. [HIGH] Secreto en claro (cls._warnings_helper_token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/test/test_support.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 30: cls._warnings_helper_token = su******** (33 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 93. [HIGH] Secreto en claro (cls._test_support_token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/test/test_support.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 33: cls._test_support_token = su******** (33 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 94. [HIGH] Secreto en claro (Token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/tokenize.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 127: Token = Ig**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 95. [HIGH] Secreto en claro (PseudoToken)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/tokenize.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 135: PseudoToken = Wh******** (10 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 96. [HIGH] Secreto en claro (comment_token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/tokenize.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 500: comment_token = li******** (18 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 97. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/tokenize.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 553: token = li******** (15 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 98. [HIGH] Secreto en claro (token_type)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/tokenize.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 661: token_type = to******** (10 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 99. [HIGH] Secreto en claro (token_type)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/tokenize.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 663: token_type = to******** (16 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 100. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/urllib/parse.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 201: password = us******** (19 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 101. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/urllib/parse.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 231: password = us******** (20 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 102. [HIGH] Secreto en claro (passwd)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/urllib/parse.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 1102: passwd = us******** (15 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 103. [HIGH] Secreto en claro (passwd)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/urllib/request.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 56: passwd = ge******** (13 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 104. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/urllib/request.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 901: password = HT******** (39 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 105. [HIGH] Secreto en claro (password_mgr)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/urllib/request.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 960: password_mgr = No**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 106. [HIGH] Secreto en claro (self.passwd)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/urllib/request.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 963: self.passwd = pa******** (12 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 107. [HIGH] Secreto en claro (self.add_password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/urllib/request.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 964: self.add_password = se******** (24 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 108. [HIGH] Secreto en claro (passwd)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/urllib/request.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 1030: passwd = se******** (35 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 109. [HIGH] Secreto en claro (passwd)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/urllib/request.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 1091: passwd = No**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 110. [HIGH] Secreto en claro (self.passwd)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/urllib/request.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 1094: self.passwd = pa**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 111. [HIGH] Secreto en claro (self.add_password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/urllib/request.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 1095: self.add_password = se******** (24 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 112. [HIGH] Secreto en claro (passwd)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/urllib/request.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 1552: passwd = pa**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 113. [HIGH] Secreto en claro (NMTOKEN)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/xml/dom/expatbuilder.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 56: NMTOKEN = mi******** (21 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 114. [HIGH] Secreto en claro (NMTOKENS)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/xml/dom/expatbuilder.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 57: NMTOKENS = mi******** (21 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 115. [HIGH] Secreto en claro (xpath_tokenizer_re)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/xml/etree/ElementPath.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 61: xpath_tokenizer_re = re******** (11 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 116. [HIGH] Secreto en claro (pwd)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/zipfile.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 1451: pwd = ex****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 117. [HIGH] Secreto en claro (pwd)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/zipfile.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 1475: pwd = No**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 118. [HIGH] Secreto en claro (pwd)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/zipfile.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 1499: pwd = ex****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 119. [HIGH] Secreto en claro (pwd)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/zipfile.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 1566: pwd = se****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 120. [HIGH] Secreto en claro (pwd)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/zipfile.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 1619: pwd = No**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 121. [HIGH] Secreto en claro (pwd)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/zipfile.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 1632: pwd = No**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 122. [HIGH] Secreto en claro (pwd)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/zipfile.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 1700: pwd = pw** (4 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 123. [HIGH] Secreto en claro (pwd)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.10/zipfile.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 2361: pwd = pw** (4 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 124. [HIGH] Secreto en claro (self.password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.11/distutils/command/register.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 74: self.password = co***** (7 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 125. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.11/distutils/command/register.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 117: password = se**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 126. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.11/distutils/command/register.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 132: password = se******** (13 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 127. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.11/distutils/command/register.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 158: password = ge******** (16 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 128. [HIGH] Secreto en claro (self.distribution.password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.11/distutils/command/register.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 175: self.distribution.password = pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 129. [HIGH] Secreto en claro (password_mgr)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.11/distutils/command/register.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 286: password_mgr = au*** (5 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 130. [HIGH] Secreto en claro (self.password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.11/distutils/command/upload.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 59: self.password = co***** (7 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 131. [HIGH] Secreto en claro (self.password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.11/distutils/command/upload.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 66: self.password = se******** (26 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 132. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.11/distutils/config.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 106: password = co******** (17 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 133. [HIGH] Secreto en claro (node_token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.11/lib2to3/btm_matcher.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 112: node_token = cu******** (22 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 134. [HIGH] Secreto en claro (node_token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.11/lib2to3/btm_matcher.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 114: node_token = cu******** (21 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 135. [HIGH] Secreto en claro (tokens)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.11/lib2to3/btm_utils.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 9: tokens = gr******** (13 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 136. [HIGH] Secreto en claro (token_labels)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.11/lib2to3/btm_utils.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 10: token_labels = to*** (5 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 137. [HIGH] Secreto en claro (tokens)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.11/lib2to3/patcomp.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 31: tokens = to******** (53 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 138. [HIGH] Secreto en claro (TOKEN)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.11/lib2to3/patcomp.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 182: TOKEN = No*** (5 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 139. [HIGH] Secreto en claro (tokens)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.11/lib2to3/pgen2/driver.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 88: tokens = to******** (41 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 140. [HIGH] Secreto en claro (tokens)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.11/lib2to3/pgen2/driver.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 102: tokens = to******** (52 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 141. [HIGH] Secreto en claro (itoken)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.11/lib2to3/pgen2/pgen.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 99: itoken = gr******** (20 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 142. [HIGH] Secreto en claro (tokeneater)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.11/lib2to3/pgen2/tokenize.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 23: tokeneater = pr******** (11 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 143. [HIGH] Secreto en claro (Token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.11/lib2to3/pgen2/tokenize.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 100: Token = Ig**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 144. [HIGH] Secreto en claro (PseudoToken)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.11/lib2to3/pgen2/tokenize.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 108: PseudoToken = Wh******** (10 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 145. [HIGH] Secreto en claro (tokeneater)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.11/lib2to3/pgen2/tokenize.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 148: tokeneater = pr******** (12 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 146. [HIGH] Secreto en claro (comment_token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.11/lib2to3/pgen2/tokenize.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 408: comment_token = li******** (18 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 147. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.11/lib2to3/pgen2/tokenize.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 478: token = li******** (15 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 148. [HIGH] Secreto en claro (tokens)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3.11/lib2to3/refactor.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 644: tokens = to******** (45 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 149. [HIGH] Secreto en claro (passphrase)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/Cryptodome/IO/PEM.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 106: passphrase = No**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 150. [HIGH] Secreto en claro (passphrase)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/Cryptodome/IO/PKCS8.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 144: passphrase = No**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 151. [HIGH] Secreto en claro (passphrase)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/Cryptodome/IO/_PBES.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 130: passphrase = by** (4 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 152. [HIGH] Secreto en claro (passphrase)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/Cryptodome/IO/_PBES.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 188: passphrase = by** (4 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 153. [HIGH] Secreto en claro (passphrase)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/Cryptodome/IO/_PBES.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 323: passphrase = by** (4 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 154. [HIGH] Secreto en claro (passphrase)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/Cryptodome/PublicKey/DSA.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 604: passphrase = No**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 155. [HIGH] Secreto en claro (passphrase)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/Cryptodome/PublicKey/ECC.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 627: passphrase = pa******** (10 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 156. [HIGH] Secreto en claro (passphrase)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/Cryptodome/PublicKey/ECC.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 719: passphrase = ar******* (9 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 157. [HIGH] Secreto en claro (passphrase)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/Cryptodome/PublicKey/ECC.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 738: passphrase = pa******** (10 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 158. [HIGH] Secreto en claro (passphrase)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/Cryptodome/PublicKey/ECC.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 1077: passphrase = No**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 159. [HIGH] Secreto en claro (passphrase)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/Cryptodome/PublicKey/RSA.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 719: passphrase = No**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 160. [HIGH] Secreto en claro (pwd_sha512)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/Cryptodome/PublicKey/_openssh.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 106: pwd_sha512 = SH******** (29 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 161. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/Cryptodome/SelfTest/Protocol/test_KDF.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 106: password = v[** (4 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 162. [HIGH] Secreto en claro (secret2)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/Cryptodome/SelfTest/Protocol/test_SecretSharing.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 234: secret2 = Sh******** (26 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 163. [HIGH] Secreto en claro (secret3)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/Cryptodome/SelfTest/Protocol/test_SecretSharing.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 237: secret3 = Sh******** (16 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 164. [HIGH] Secreto en claro (secret2)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/Cryptodome/SelfTest/Protocol/test_SecretSharing.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 246: secret2 = Sh******** (25 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 165. [HIGH] Secreto en claro (passphrase)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/Cryptodome/SelfTest/PublicKey/test_import_DSA.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 285: passphrase = PW***** (7 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 166. [HIGH] Secreto en claro (passphrase)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/Cryptodome/SelfTest/PublicKey/test_import_DSA.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 350: passphrase = PW***** (7 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 167. [HIGH] Secreto en claro (passphrase)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/Cryptodome/SelfTest/PublicKey/test_import_DSA.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 361: passphrase = PW***** (7 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 168. [HIGH] Secreto en claro (passphrase)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/Cryptodome/SelfTest/PublicKey/test_import_ECC.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 558: passphrase = se**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 169. [HIGH] Secreto en claro (passphrase)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/Cryptodome/SelfTest/PublicKey/test_import_ECC.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 570: passphrase = se**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 170. [HIGH] Secreto en claro (passphrase)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/Cryptodome/SelfTest/PublicKey/test_import_ECC.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 623: passphrase = se**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 171. [HIGH] Secreto en claro (passphrase)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/Cryptodome/SelfTest/PublicKey/test_import_ECC.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 656: passphrase = se**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 172. [HIGH] Secreto en claro (passphrase)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/Cryptodome/SelfTest/PublicKey/test_import_ECC.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 686: passphrase = se**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 173. [HIGH] Secreto en claro (passphrase)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/Cryptodome/SelfTest/PublicKey/test_import_ECC.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 690: passphrase = se**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 174. [HIGH] Secreto en claro (passphrase)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/Cryptodome/SelfTest/PublicKey/test_import_ECC.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 699: passphrase = se**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 175. [HIGH] Secreto en claro (passphrase)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/Cryptodome/SelfTest/PublicKey/test_import_ECC.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 703: passphrase = se**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 176. [HIGH] Secreto en claro (passphrase)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/Cryptodome/SelfTest/PublicKey/test_import_ECC.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 710: passphrase = se**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 177. [HIGH] Secreto en claro (passphrase)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/Cryptodome/SelfTest/PublicKey/test_import_ECC.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 723: passphrase = se**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 178. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/Cryptodome/SelfTest/loader.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 102: token = re******** (20 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 179. [HIGH] Secreto en claro (re_lit_str_token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/PIL/PdfParser.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 878: re_lit_str_token = re******** (11 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 180. [HIGH] Secreto en claro (tmp_secret_keyring)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/apt/auth.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 160: tmp_secret_keyring = os******** (28 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 181. [HIGH] Secreto en claro (tokens)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/aptsources/distinfo.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 271: tokens = li******** (11 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 182. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/cryptography/fernet.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 74: token = by*** (5 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 183. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/cryptography/fernet.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 83: token = by*** (5 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 184. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/cryptography/fernet.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 92: token = by**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 185. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/cryptography/fernet.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 99: token = by**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 186. [HIGH] Secreto en claro (password_ptr)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/cryptography/hazmat/backends/openssl/backend.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 1427: password_ptr = se******** (31 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 187. [HIGH] Secreto en claro (userdata.password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/cryptography/hazmat/backends/openssl/backend.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 1428: userdata.password = pa******** (12 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 188. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/cryptography/hazmat/backends/openssl/backend.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 1907: password = en******** (29 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 189. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/cryptography/hazmat/backends/openssl/backend.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 2586: password = en******** (29 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 190. [HIGH] Secreto en claro (Cryptography_HAS_PSK)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/cryptography/hazmat/bindings/openssl/_conditional.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 318: Cryptography_HAS_PSK = cr******** (20 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 191. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/cryptography/hazmat/primitives/_serialization.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 47: password = by***** (7 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 192. [HIGH] Secreto en claro (self.password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/cryptography/hazmat/primitives/_serialization.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 51: self.password = pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 193. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/cryptography/hazmat/primitives/serialization/base.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 17: password = ty******** (22 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 194. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/cryptography/hazmat/primitives/serialization/base.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 34: password = ty******** (22 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 195. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/cryptography/hazmat/primitives/serialization/pkcs12.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 21: password = ty******** (22 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 196. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/cryptography/hazmat/primitives/serialization/ssh.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 33: password = by*** (5 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 197. [HIGH] Secreto en claro (secret)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/cryptography/hazmat/primitives/serialization/ssh.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 420: secret = ke******** (12 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 198. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/cryptography/hazmat/primitives/serialization/ssh.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 477: password = ty******** (22 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 199. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/cryptography/hazmat/primitives/serialization/ssh.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 554: password = ty******** (22 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 200. [HIGH] Secreto en claro (AttributeOID.CHALLENGE_PASSWORD)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/cryptography/x509/oid.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 266: AttributeOID.CHALLENGE_PASSWORD = ch******** (17 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 201. [HIGH] Secreto en claro (tokens)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/dns/edns.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 248: tokens = te******** (12 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 202. [HIGH] Secreto en claro (tokens)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/dns/flags.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 50: tokens = te******** (12 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 203. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/dns/message.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 1123: token = se******** (14 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 204. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/dns/message.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 1129: token = se******** (14 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 205. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/dns/message.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 1141: token = se******** (14 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 206. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/dns/message.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 1166: token = se******** (31 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 207. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/dns/message.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 1174: token = se******** (14 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 208. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/dns/message.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 1180: token = se******** (14 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 209. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/dns/message.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 1202: token = se******** (31 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 210. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/dns/message.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 1210: token = se******** (14 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 211. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/dns/message.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 1216: token = se******** (14 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 212. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/dns/message.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 1226: token = se******** (14 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 213. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/dns/rdata.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 492: token = to******* (9 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 214. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/dns/rdata.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 589: token = to******* (9 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 215. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/dns/rdata.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 615: token = to******** (22 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 216. [HIGH] Secreto en claro (tokens)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/dns/rdtypes/ANY/ISDN.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 51: tokens = to******** (31 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 217. [HIGH] Secreto en claro (tokens)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/dns/rdtypes/ANY/LOC.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 249: tokens = to******** (31 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 218. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/dns/rdtypes/svcbbase.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 463: token = to******* (9 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 219. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/dns/rdtypes/svcbbase.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 469: token = to******* (9 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 220. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/dns/rdtypes/svcbbase.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 480: token = to******** (26 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 221. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/dns/rdtypes/txtbase.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 61: token = to******** (25 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 222. [HIGH] Secreto en claro (tokens)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/dns/resolver.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 790: tokens = l.******* (9 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 223. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/dns/tokenizer.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 348: token = se******** (19 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 224. [HIGH] Secreto en claro (self.ungotten_token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/dns/tokenizer.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 455: self.ungotten_token = to*** (5 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 225. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/dns/tokenizer.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 463: token = se******** (10 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 226. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/dns/tokenizer.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 483: token = se******** (21 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 227. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/dns/tokenizer.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 564: token = se******** (21 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 228. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/dns/tokenizer.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 579: token = se******** (21 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 229. [HIGH] Secreto en claro (max_tokens)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/dns/tokenizer.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 584: max_tokens = No**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 230. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/dns/tokenizer.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 594: token = se******** (10 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 231. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/dns/tokenizer.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 614: token = se******** (21 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 232. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/dns/tokenizer.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 643: token = se******** (10 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 233. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/dns/tsig.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 146: token = rr******** (12 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 234. [HIGH] Secreto en claro (secret)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/dns/tsig.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 328: secret = ba******** (35 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 235. [HIGH] Secreto en claro (self.secret)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/dns/tsig.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 329: self.secret = se**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 236. [HIGH] Secreto en claro (text_secret)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/dns/tsigkeyring.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 59: text_secret = b6******** (21 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 237. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/dns/zonefile.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 63: token = se******** (14 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 238. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/dns/zonefile.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 72: token = se******** (31 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 239. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/dns/zonefile.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 76: token = se******** (14 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 240. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/dns/zonefile.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 87: token = se******** (14 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 241. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/dns/zonefile.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 97: token = se******** (14 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 242. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/dns/zonefile.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 109: token = se******** (14 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 243. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/dns/zonefile.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 205: token = se******** (14 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 244. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/dns/zonefile.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 209: token = se******** (14 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 245. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/dns/zonefile.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 218: token = se******** (14 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 246. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/dns/zonefile.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 229: token = se******** (14 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 247. [HIGH] Secreto en claro (tokens)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/docutils/parsers/rst/directives/html.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 48: tokens = na******** (12 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 248. [HIGH] Secreto en claro (apskats)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/docutils/parsers/rst/languages/lv.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 39: apskats = hi******** (10 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 249. [HIGH] Secreto en claro (tokens)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/docutils/parsers/rst/states.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 1551: tokens = op******** (20 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 250. [HIGH] Secreto en claro (tokennames)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/docutils/utils/code_analyzer.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 48: tokennames = sh*** (5 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 251. [HIGH] Secreto en claro (self.tokennames)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/docutils/utils/code_analyzer.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 54: self.tokennames = to******** (10 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 252. [HIGH] Secreto en claro (tokens)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/docutils/utils/code_analyzer.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 99: tokens = py******** (22 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 253. [HIGH] Secreto en claro (self.tokens)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/docutils/utils/code_analyzer.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 123: self.tokens = to**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 254. [HIGH] Secreto en claro (prev_token_last_char)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/docutils/utils/smartquotes.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 582: prev_token_last_char = te******* (9 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 255. [HIGH] Secreto en claro (prev_token_last_char)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/docutils/utils/smartquotes.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 620: prev_token_last_char = la******* (9 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 256. [HIGH] Secreto en claro (token_match)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/docutils/utils/smartquotes.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 896: token_match = ta******** (21 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 257. [HIGH] Secreto en claro (token_match)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/docutils/utils/smartquotes.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 906: token_match = ta******** (20 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 258. [HIGH] Secreto en claro (tokenclass)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/docutils/writers/odf_odt/pygmentsformatter.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 28: tokenclass = py******** (20 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 259. [HIGH] Secreto en claro (tokenclass)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/docutils/writers/odf_odt/pygmentsformatter.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 77: tokenclass = py******** (20 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 260. [HIGH] Secreto en claro (STATUS_BAD_PASSPHRASE)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/gpg/constants/__init__.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 50: STATUS_BAD_PASSPHRASE = BA******** (14 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 261. [HIGH] Secreto en claro (STATUS_GOOD_PASSPHRASE)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/gpg/constants/__init__.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 80: STATUS_GOOD_PASSPHRASE = GO******** (15 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 262. [HIGH] Secreto en claro (STATUS_MISSING_PASSPHRASE)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/gpg/constants/__init__.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 97: STATUS_MISSING_PASSPHRASE = MI******** (18 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 263. [HIGH] Secreto en claro (STATUS_NEED_PASSPHRASE)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/gpg/constants/__init__.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 99: STATUS_NEED_PASSPHRASE = NE******** (15 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 264. [HIGH] Secreto en claro (STATUS_NEED_PASSPHRASE_PIN)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/gpg/constants/__init__.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 100: STATUS_NEED_PASSPHRASE_PIN = NE******** (19 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 265. [HIGH] Secreto en claro (STATUS_NEED_PASSPHRASE_SYM)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/gpg/constants/__init__.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 101: STATUS_NEED_PASSPHRASE_SYM = NE******** (19 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 266. [HIGH] Secreto en claro (BAD_PASSPHRASE)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/gpg/constants/status.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 31: BAD_PASSPHRASE = BA******** (14 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 267. [HIGH] Secreto en claro (GOOD_PASSPHRASE)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/gpg/constants/status.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 61: GOOD_PASSPHRASE = GO******** (15 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 268. [HIGH] Secreto en claro (MISSING_PASSPHRASE)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/gpg/constants/status.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 78: MISSING_PASSPHRASE = MI******** (18 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 269. [HIGH] Secreto en claro (NEED_PASSPHRASE)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/gpg/constants/status.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 80: NEED_PASSPHRASE = NE******** (15 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 270. [HIGH] Secreto en claro (NEED_PASSPHRASE_PIN)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/gpg/constants/status.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 81: NEED_PASSPHRASE_PIN = NE******** (19 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 271. [HIGH] Secreto en claro (NEED_PASSPHRASE_SYM)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/gpg/constants/status.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 82: NEED_PASSPHRASE_SYM = NE******** (19 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 272. [HIGH] Secreto en claro (passphrase)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/gpg/core.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 867: passphrase = No**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 273. [HIGH] Secreto en claro (secret)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/gpg/core.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 1212: secret = Fa***** (7 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 274. [HIGH] Secreto en claro (GPGME_KEYLIST_MODE_WITH_SECRET)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/gpg/gpgme.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 457: GPGME_KEYLIST_MODE_WITH_SECRET = _g******** (37 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 275. [HIGH] Secreto en claro (GPGME_EXPORT_MODE_SECRET)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/gpg/gpgme.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 483: GPGME_EXPORT_MODE_SECRET = _g******** (31 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 276. [HIGH] Secreto en claro (GPGME_IMPORT_SECRET)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/gpg/gpgme.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 1389: GPGME_IMPORT_SECRET = _g******** (26 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 277. [HIGH] Secreto en claro (GPGME_CREATE_NOPASSWD)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/gpg/gpgme.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 1490: GPGME_CREATE_NOPASSWD = _g******** (28 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 278. [HIGH] Secreto en claro (GPGME_DELETE_ALLOW_SECRET)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/gpg/gpgme.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 1593: GPGME_DELETE_ALLOW_SECRET = _g******** (32 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 279. [HIGH] Secreto en claro (GPGME_STATUS_NEED_PASSPHRASE)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/gpg/gpgme.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 2080: GPGME_STATUS_NEED_PASSPHRASE = _g******** (35 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 280. [HIGH] Secreto en claro (GPGME_STATUS_BAD_PASSPHRASE)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/gpg/gpgme.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 2090: GPGME_STATUS_BAD_PASSPHRASE = _g******** (34 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 281. [HIGH] Secreto en claro (GPGME_STATUS_NEED_PASSPHRASE_SYM)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/gpg/gpgme.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 2096: GPGME_STATUS_NEED_PASSPHRASE_SYM = _g******** (39 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 282. [HIGH] Secreto en claro (GPGME_STATUS_MISSING_PASSPHRASE)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/gpg/gpgme.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 2102: GPGME_STATUS_MISSING_PASSPHRASE = _g******** (38 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 283. [HIGH] Secreto en claro (GPGME_STATUS_GOOD_PASSPHRASE)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/gpg/gpgme.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 2104: GPGME_STATUS_GOOD_PASSPHRASE = _g******** (35 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 284. [HIGH] Secreto en claro (tokens)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/mako/ext/autohandler.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 42: tokens = re******** (12 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 285. [HIGH] Secreto en claro (self.md.toc_tokens)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/markdown/extensions/toc.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 315: self.md.toc_tokens = to******** (10 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 286. [HIGH] Secreto en claro (tokensStart)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pkg_resources/_vendor/pyparsing.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 1381: tokensStart = pr**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 287. [HIGH] Secreto en claro (tokens)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pkg_resources/_vendor/pyparsing.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 1384: tokens = se******** (15 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 288. [HIGH] Secreto en claro (tokensStart)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pkg_resources/_vendor/pyparsing.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 1399: tokensStart = pr**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 289. [HIGH] Secreto en claro (tokens)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pkg_resources/_vendor/pyparsing.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 1402: tokens = se******** (15 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 290. [HIGH] Secreto en claro (tokens)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pkg_resources/_vendor/pyparsing.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 1406: tokens = se******** (15 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 291. [HIGH] Secreto en claro (tokens)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pkg_resources/_vendor/pyparsing.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 1408: tokens = se******** (15 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 292. [HIGH] Secreto en claro (tokens)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pkg_resources/_vendor/pyparsing.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 1644: tokens = se******** (12 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 293. [HIGH] Secreto en claro (exprtokens)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pkg_resources/_vendor/pyparsing.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 3408: exprtokens = e.******* (9 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 294. [HIGH] Secreto en claro (exprtokens)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pkg_resources/_vendor/pyparsing.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 3417: exprtokens = e.******* (9 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 295. [HIGH] Secreto en claro (tokens)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pkg_resources/_vendor/pyparsing.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 4005: tokens = se******** (17 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 296. [HIGH] Secreto en claro (tokentype)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/filters/__init__.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 719: tokentype = Na******** (13 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 297. [HIGH] Secreto en claro (tokentype)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/filters/__init__.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 739: tokentype = op******** (12 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 298. [HIGH] Secreto en claro (self.tokentype)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/filters/__init__.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 743: self.tokentype = Na******** (13 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 299. [HIGH] Secreto en claro (tokenmerge)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/filters/__init__.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 935: tokenmerge = To******** (16 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 300. [HIGH] Secreto en claro (otokentype)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/formatters/svg.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 176: otokentype = to******* (9 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 301. [HIGH] Secreto en claro (tokentype)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/formatters/svg.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 178: tokentype = to******** (16 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 302. [HIGH] Secreto en claro (tokens)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/lexer.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 473: tokens = pr******** (16 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 303. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/lexer.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 500: token = cl******** (27 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 304. [HIGH] Secreto en claro (tokendefs)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/lexer.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 511: tokendefs = No**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 305. [HIGH] Secreto en claro (tokendefs)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/lexer.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 514: tokendefs = to******* (9 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 306. [HIGH] Secreto en claro (cls._tokens)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/lexer.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 577: cls._tokens = cl******** (21 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 307. [HIGH] Secreto en claro (tokendefs)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/lexer.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 624: tokendefs = se******** (12 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 308. [HIGH] Secreto en claro (statetokens)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/lexer.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 626: statetokens = to******** (25 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 309. [HIGH] Secreto en claro (statetokens)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/lexer.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 660: statetokens = to******** (25 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 310. [HIGH] Secreto en claro (statetokens)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/lexer.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 669: statetokens = to******** (10 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 311. [HIGH] Secreto en claro (tokendefs)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/lexer.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 705: tokendefs = se******** (12 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 312. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/lexers/c_cpp.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 219: token = Ke******** (12 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 313. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/lexers/c_cpp.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 221: token = Ke******** (12 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 314. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/lexers/c_cpp.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 223: token = Ke******** (12 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 315. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/lexers/c_cpp.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 225: token = Ke******** (12 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 316. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/lexers/c_like.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 311: token = Ke******** (12 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 317. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/lexers/c_like.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 313: token = Ke******** (12 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 318. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/lexers/c_like.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 315: token = Na******** (12 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 319. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/lexers/c_like.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 317: token = Ke******** (14 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 320. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/lexers/c_like.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 319: token = Ke******** (16 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 321. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/lexers/c_like.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 321: token = Na******** (13 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 322. [HIGH] Secreto en claro (type_annotation_token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/lexers/csound.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 219: type_annotation_token = Ke******** (12 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 323. [HIGH] Secreto en claro (type_annotation_token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/lexers/csound.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 227: type_annotation_token = Na** (4 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 324. [HIGH] Secreto en claro (self._tokens)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/lexers/dotnet.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 134: self._tokens = se******** (38 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 325. [HIGH] Secreto en claro (self._tokens)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/lexers/dotnet.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 136: self._tokens = se******** (23 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 326. [HIGH] Secreto en claro (self._tokens)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/lexers/dotnet.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 301: self._tokens = se******** (38 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 327. [HIGH] Secreto en claro (self._tokens)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/lexers/dotnet.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 303: self._tokens = se******** (23 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 328. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/lexers/erlang.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 304: token = St******** (12 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 329. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/lexers/erlang.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 527: token = Ge******** (13 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 330. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/lexers/graphics.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 514: token = Na******** (13 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 331. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/lexers/graphics.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 516: token = Na******** (13 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 332. [HIGH] Secreto en claro (tokenType)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/lexers/haskell.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 712: tokenType = Na******** (14 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 333. [HIGH] Secreto en claro (tokenTypeDef)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/lexers/haskell.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 713: tokenTypeDef = Na******** (10 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 334. [HIGH] Secreto en claro (tokenConstructor)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/lexers/haskell.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 714: tokenConstructor = Ge******** (12 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 335. [HIGH] Secreto en claro (previous_token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/lexers/int_fiction.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 514: previous_token = to*** (5 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 336. [HIGH] Secreto en claro (self._tokens)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/lexers/int_fiction.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 725: self._tokens = se******** (38 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 337. [HIGH] Secreto en claro (self._tokens)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/lexers/int_fiction.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 727: self._tokens = se******** (23 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 338. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/lexers/int_fiction.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 775: token = St******** (13 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 339. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/lexers/int_fiction.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 823: token = St******** (13 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 340. [HIGH] Secreto en claro (host_token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/lexers/int_fiction.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 850: host_token = St******** (13 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 341. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/lexers/int_fiction.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 1352: token = Co***** (7 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 342. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/lexers/lilypond.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 71: token = To******** (33 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 343. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/lexers/lilypond.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 73: token = To******** (32 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 344. [HIGH] Secreto en claro (tokens)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/lexers/lisp.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 2290: tokens = Re******** (38 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 345. [HIGH] Secreto en claro (tokens)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/lexers/lisp.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 2291: tokens = se******** (29 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 346. [HIGH] Secreto en claro (tokens)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/lexers/lisp.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 2292: tokens = se******** (34 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 347. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/lexers/lisp.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 2312: token = se******** (23 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 348. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/lexers/lisp.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 2314: token = Na******** (12 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 349. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/lexers/lisp.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 2326: token = Ke******** (12 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 350. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/lexers/lisp.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 2330: token = Ke******** (12 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 351. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/lexers/lisp.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 2335: token = Na******** (14 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 352. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/lexers/lisp.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 2338: token = Na******** (13 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 353. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/lexers/lisp.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 2351: token = Na******** (13 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 354. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/lexers/ml.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 77: token = Er*** (5 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 355. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/lexers/ml.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 79: token = Na******** (14 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 356. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/lexers/ml.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 85: token = Er*** (5 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 357. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/lexers/ml.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 87: token = Er*** (5 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 358. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/lexers/ml.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 89: token = Na** (4 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 359. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/lexers/ml.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 95: token = Ke******** (16 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 360. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/lexers/ml.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 97: token = Pu******** (11 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 361. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/lexers/ml.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 99: token = Na** (4 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 362. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/lexers/modula2.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 1467: token = Ke******** (16 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 363. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/lexers/modula2.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 1472: token = Na******** (12 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 364. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/lexers/modula2.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 1477: token = Na******** (19 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 365. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/lexers/modula2.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 1483: token = Na******** (14 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 366. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/lexers/modula2.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 1485: token = Na******** (19 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 367. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/lexers/modula2.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 1490: token = Na******** (14 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 368. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/lexers/modula2.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 1493: token = Na******** (10 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 369. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/lexers/modula2.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 1496: token = Na******** (13 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 370. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/lexers/modula2.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 1499: token = Na******** (13 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 371. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/lexers/modula2.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 1502: token = Na******** (13 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 372. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/lexers/objective.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 187: token = Na******** (19 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 373. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/lexers/objective.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 501: token = Na******** (19 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 374. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/lexers/pascal.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 326: token = Er*** (5 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 375. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/lexers/pascal.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 330: token = Te** (4 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 376. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/lexers/pascal.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 333: token = Co******** (15 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 377. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/lexers/pascal.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 335: token = Co******** (17 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 378. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/lexers/pascal.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 337: token = Co******** (14 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 379. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/lexers/pascal.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 339: token = Op****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 380. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/lexers/pascal.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 344: token = Pu******** (11 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 381. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/lexers/pascal.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 362: token = Na******** (19 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 382. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/lexers/pascal.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 364: token = Ke***** (7 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 383. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/lexers/pascal.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 393: token = Ke******** (14 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 384. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/lexers/pawn.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 123: token = Ke******** (12 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 385. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/lexers/pawn.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 125: token = Na******** (12 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 386. [HIGH] Secreto en claro (values_and_tokens)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/lexers/robotframework.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 187: values_and_tokens = se******** (20 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 387. [HIGH] Secreto en claro (values_and_tokens)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/lexers/robotframework.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 190: values_and_tokens = [(***** (7 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 388. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/lexers/robotframework.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 309: token = se******** (18 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 389. [HIGH] Secreto en claro (prev_tokenizer)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/lexers/robotframework.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 318: prev_tokenizer = No**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 390. [HIGH] Secreto en claro (self._tokenizer)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/lexers/robotframework.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 319: self._tokenizer = se******** (23 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 391. [HIGH] Secreto en claro (self._prev_tokenizer)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/lexers/robotframework.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 320: self._prev_tokenizer = pr******** (14 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 392. [HIGH] Secreto en claro (self._tokenizer)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/lexers/robotframework.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 325: self._tokenizer = se******** (20 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 393. [HIGH] Secreto en claro (prev_tokenizer)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/lexers/robotframework.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 342: prev_tokenizer = se******** (16 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 394. [HIGH] Secreto en claro (_tokenizer_class)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/lexers/robotframework.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 346: _tokenizer_class = Co***** (7 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 395. [HIGH] Secreto en claro (_tokenizer_class)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/lexers/robotframework.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 353: _tokenizer_class = Va****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 396. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/lexers/scripting.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 228: token = Op****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 397. [HIGH] Secreto en claro (_core_token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/lexers/shell.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 278: _core_token = _c******** (11 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 398. [HIGH] Secreto en claro (_core_token_compound)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/lexers/shell.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 279: _core_token_compound = _c******** (20 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 399. [HIGH] Secreto en claro (_stoken)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/lexers/shell.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 283: _stoken = _s***** (7 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 400. [HIGH] Secreto en claro (_token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/lexers/shell.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 365: _token = _t**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 401. [HIGH] Secreto en claro (_core_token_compound)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/lexers/shell.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 427: _core_token_compound = _c******** (20 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 402. [HIGH] Secreto en claro (_stoken)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/lexers/shell.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 428: _stoken = _s***** (7 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 403. [HIGH] Secreto en claro (out_token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/lexers/sql.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 350: out_token = Ge******** (14 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 404. [HIGH] Secreto en claro (out_token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/lexers/sql.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 362: out_token = Ge******** (13 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 405. [HIGH] Secreto en claro (tokens)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/lexers/templates.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 77: tokens = se******** (26 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 406. [HIGH] Secreto en claro (Token.Keyword)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/styles/lilypond.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 30: Token.Keyword = bo** (4 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 407. [HIGH] Secreto en claro (Token.Comment)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/styles/lilypond.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 31: Token.Comment = it**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 408. [HIGH] Secreto en claro (Token.String.Symbol)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/styles/lilypond.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 34: Token.String.Symbol = no******* (9 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 409. [HIGH] Secreto en claro (Token.Name.Builtin.MusicCommand)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/styles/lilypond.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 42: Token.Name.Builtin.MusicCommand = bo** (4 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 410. [HIGH] Secreto en claro (Token.Name.Builtin.PaperVariable)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/styles/lilypond.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 43: Token.Name.Builtin.PaperVariable = bo** (4 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 411. [HIGH] Secreto en claro (Token.Name.Builtin.HeaderVariable)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/styles/lilypond.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 44: Token.Name.Builtin.HeaderVariable = bo** (4 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 412. [HIGH] Secreto en claro (Token.Name.Builtin.MusicFunction)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/styles/lilypond.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 45: Token.Name.Builtin.MusicFunction = bo** (4 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 413. [HIGH] Secreto en claro (Token.Name.Builtin.Clef)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/styles/lilypond.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 46: Token.Name.Builtin.Clef = bo** (4 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 414. [HIGH] Secreto en claro (Token.Name.Builtin.Scale)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/styles/lilypond.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 47: Token.Name.Builtin.Scale = bo** (4 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 415. [HIGH] Secreto en claro (Token.Name.Builtin.SchemeFunction)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/styles/lilypond.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 51: Token.Name.Builtin.SchemeFunction = bo** (4 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 416. [HIGH] Secreto en claro (Token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/styles/solarized.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 21: Token = co***** (7 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 417. [HIGH] Secreto en claro (Token.Token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/token.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 80: Token.Token = To*** (5 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 418. [HIGH] Secreto en claro (Token.String)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/token.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 81: Token.String = St**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 419. [HIGH] Secreto en claro (Token.Number)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/pygments/token.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 82: Token.Number = Nu**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 420. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/requests/adapters.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 185: password = pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 421. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/requests/auth.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 63: password = pa******** (16 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 422. [HIGH] Secreto en claro (self.password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/requests/auth.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 84: self.password = pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 423. [HIGH] Secreto en claro (self.password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/requests/auth.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 113: self.password = pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 424. [HIGH] Secreto en claro (tokens)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/requests/utils.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 469: tokens = he******** (13 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 425. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/requests_toolbelt/adapters/x509.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 87: password = kw******** (11 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 426. [HIGH] Secreto en claro (password_bytes)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/requests_toolbelt/adapters/x509.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 102: password_bytes = pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 427. [HIGH] Secreto en claro (password_bytes)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/requests_toolbelt/adapters/x509.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 104: password_bytes = pa******** (16 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 428. [HIGH] Secreto en claro (self.password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/requests_toolbelt/auth/guess.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 13: self.password = pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 429. [HIGH] Secreto en claro (proxy_password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/requests_toolbelt/auth/guess.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 88: proxy_password = No**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 430. [HIGH] Secreto en claro (self.proxy_password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/requests_toolbelt/auth/guess.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 91: self.proxy_password = pr******** (14 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 431. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/requests_toolbelt/auth/guess.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 118: password = se******** (20 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 432. [HIGH] Secreto en claro (generate_random_password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/__init__.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 378: generate_random_password = _g******** (30 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 433. [HIGH] Secreto en claro (generate_random_machine_password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/__init__.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 379: generate_random_machine_password = _g******** (38 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 434. [HIGH] Secreto en claro (check_password_quality)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/__init__.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 380: check_password_quality = _g******** (28 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 435. [HIGH] Secreto en claro (self.badpassword_frequency)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/emulate/traffic.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 385: self.badpassword_frequency = ba******** (21 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 436. [HIGH] Secreto en claro (unicodePwd)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/emulate/traffic.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 1888: unicodePwd = ut******* (9 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 437. [HIGH] Secreto en claro (unicodePwd)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/emulate/traffic.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 1901: unicodePwd = ut***** (7 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 438. [HIGH] Secreto en claro (pwd)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/emulate/traffic_packets.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 573: pwd = ne******** (29 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 439. [HIGH] Secreto en claro (pwd.length)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/emulate/traffic_packets.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 574: pwd.length = pw***** (7 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 440. [HIGH] Secreto en claro (pwd.data)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/emulate/traffic_packets.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 575: pwd.data = fi**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 441. [HIGH] Secreto en claro (MinimumPasswordAge)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/gp_sec_ext.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 127: MinimumPasswordAge = mi******* (9 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 442. [HIGH] Secreto en claro (MaximumPasswordAge)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/gp_sec_ext.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 128: MaximumPasswordAge = ma******* (9 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 443. [HIGH] Secreto en claro (MinimumPasswordLength)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/gp_sec_ext.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 129: MinimumPasswordLength = mi******** (12 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 444. [HIGH] Secreto en claro (PasswordComplexity)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/gp_sec_ext.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 130: PasswordComplexity = pw******** (13 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 445. [HIGH] Secreto en claro (ctx.plaintext_secrets)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/join.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 78: ctx.plaintext_secrets = pl******** (17 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 446. [HIGH] Secreto en claro (token_res)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/join.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 248: token_res = ma******** (41 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 447. [HIGH] Secreto en claro (newpassword)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/join.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 737: newpassword = ct******** (14 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 448. [HIGH] Secreto en claro (newpassword)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/join.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 804: newpassword = ct******** (12 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 449. [HIGH] Secreto en claro (plaintext_secrets)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/join.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 872: plaintext_secrets = ct******** (21 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 450. [HIGH] Secreto en claro (clear_value.password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/join.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 1336: clear_value.password = pa******** (13 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 451. [HIGH] Secreto en claro (clearTextPassword)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/join.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 1396: clearTextPassword = ct******** (25 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 452. [HIGH] Secreto en claro (include_secrets)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/join.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 1554: include_secrets = in******** (15 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 453. [HIGH] Secreto en claro (include_secrets)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/join.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 1635: include_secrets = in******** (15 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 454. [HIGH] Secreto en claro (--password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/netcmd/computer.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 335: --password = op***** (7 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 455. [HIGH] Secreto en claro (--password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/netcmd/computer.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 424: --password = pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 456. [HIGH] Secreto en claro (--password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/netcmd/contact.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 169: --password = Pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 457. [HIGH] Secreto en claro (--password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/netcmd/contact.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 327: --password = Pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 458. [HIGH] Secreto en claro (--password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/netcmd/contact.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 464: --password = Pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 459. [HIGH] Secreto en claro (plaintext_secrets)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/netcmd/domain.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 509: plaintext_secrets = pl******** (17 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 460. [HIGH] Secreto en claro (plaintext_secrets)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/netcmd/domain.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 601: plaintext_secrets = pl******** (17 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 461. [HIGH] Secreto en claro (plaintext_secrets)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/netcmd/domain.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 609: plaintext_secrets = pl******** (17 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 462. [HIGH] Secreto en claro (plaintext_secrets)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/netcmd/domain.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 703: plaintext_secrets = pl******** (17 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 463. [HIGH] Secreto en claro (plaintext_secrets)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/netcmd/domain.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 712: plaintext_secrets = pl******** (17 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 464. [HIGH] Secreto en claro (max_pwd_age_ticks)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/netcmd/domain.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 1375: max_pwd_age_ticks = sa******** (21 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 465. [HIGH] Secreto en claro (min_pwd_age_ticks)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/netcmd/domain.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 1376: min_pwd_age_ticks = sa******** (21 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 466. [HIGH] Secreto en claro (pwd_props)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/netcmd/domain.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 1380: pwd_props = pw******* (9 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 467. [HIGH] Secreto en claro (pwd_props)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/netcmd/domain.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 1383: pwd_props = pw******* (9 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 468. [HIGH] Secreto en claro (pwd_props)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/netcmd/domain.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 1388: pwd_props = pw******* (9 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 469. [HIGH] Secreto en claro (include_secrets)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/netcmd/domain_backup.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 262: include_secrets = in******** (15 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 470. [HIGH] Secreto en claro (secrets_path)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/netcmd/domain_backup.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 621: secrets_path = os******** (24 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 471. [HIGH] Secreto en claro (include_secrets)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/netcmd/domain_backup.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 870: include_secrets = in******** (15 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 472. [HIGH] Secreto en claro (secrets_path)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/netcmd/domain_backup.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 996: secrets_path = os******** (24 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 473. [HIGH] Secreto en claro (include_secrets)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/netcmd/drs.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 780: include_secrets = in******** (15 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 474. [HIGH] Secreto en claro (ro-repl-secret-sync)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/netcmd/dsacl.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 166: ro-repl-secret-sync = GU******** (28 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 475. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/netcmd/gpo.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 535: token = se******** (22 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 476. [HIGH] Secreto en claro (nopassword)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/netcmd/gpo.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 1870: nopassword = en******** (11 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 477. [HIGH] Secreto en claro (nopassword)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/netcmd/gpo.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 1949: nopassword = e.***** (7 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 478. [HIGH] Secreto en claro (MinimumPasswordAge)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/netcmd/gpo.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 2069: MinimumPasswordAge = Sy**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 479. [HIGH] Secreto en claro (MaximumPasswordAge)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/netcmd/gpo.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 2070: MaximumPasswordAge = Sy**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 480. [HIGH] Secreto en claro (MinimumPasswordLength)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/netcmd/gpo.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 2071: MinimumPasswordLength = Sy**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 481. [HIGH] Secreto en claro (PasswordComplexity)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/netcmd/gpo.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 2072: PasswordComplexity = Sy**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 482. [HIGH] Secreto en claro (--password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/netcmd/group.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 677: --password = pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 483. [HIGH] Secreto en claro (--password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/netcmd/group.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 859: --password = pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 484. [HIGH] Secreto en claro (max_pwd_age)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/netcmd/pso.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 400: max_pwd_age = ma******** (11 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 485. [HIGH] Secreto en claro (min_pwd_length)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/netcmd/pso.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 402: min_pwd_length = mi******** (15 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 486. [HIGH] Secreto en claro (min_pwd_length)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/netcmd/pso.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 409: min_pwd_length = mi******** (14 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 487. [HIGH] Secreto en claro (min_pwd_age)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/netcmd/pso.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 410: min_pwd_age = mi******** (11 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 488. [HIGH] Secreto en claro (min_pwd_ticks)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/netcmd/pso.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 481: min_pwd_ticks = re***** (7 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 489. [HIGH] Secreto en claro (max_pwd_ticks)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/netcmd/pso.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 485: max_pwd_ticks = re***** (7 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 490. [HIGH] Secreto en claro (max_pwd_age)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/netcmd/pso.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 488: max_pwd_age = ma******** (11 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 491. [HIGH] Secreto en claro (min_pwd_length)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/netcmd/pso.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 490: min_pwd_length = mi******** (15 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 492. [HIGH] Secreto en claro (min_pwd_length)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/netcmd/pso.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 497: min_pwd_length = mi******** (14 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 493. [HIGH] Secreto en claro (min_pwd_age)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/netcmd/pso.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 498: min_pwd_age = mi******** (11 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 494. [HIGH] Secreto en claro (fPARTITIONSECRET)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/netcmd/schema.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 68: fPARTITIONSECRET = in****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 495. [HIGH] Secreto en claro (force_password_change_at_next_login_req)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/netcmd/user.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 365: force_password_change_at_next_login_req = mu******** (25 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 496. [HIGH] Secreto en claro (--password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/netcmd/user.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 390: --password = pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 497. [HIGH] Secreto en claro (--password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/netcmd/user.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 392: --password = op***** (7 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 498. [HIGH] Secreto en claro (--password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/netcmd/user.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 540: --password = pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 499. [HIGH] Secreto en claro (--password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/netcmd/user.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 542: --password = op***** (7 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 500. [HIGH] Secreto en claro (--password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/netcmd/user.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 639: --password = pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 501. [HIGH] Secreto en claro (--password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/netcmd/user.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 641: --password = op***** (7 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 502. [HIGH] Secreto en claro (newpassword)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/netcmd/user.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 721: newpassword = No**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 503. [HIGH] Secreto en claro (old_password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/netcmd/user.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 727: old_password = cr******** (20 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 504. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/netcmd/user.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 731: password = ne******** (11 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 505. [HIGH] Secreto en claro (paths.secrets)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/provision/__init__.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 554: paths.secrets = os******** (30 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 506. [HIGH] Secreto en claro (paths.encrypted_secrets_key_path)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/provision/__init__.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 562: paths.encrypted_secrets_key_path = os******** (13 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 507. [HIGH] Secreto en claro (plaintext_secrets)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/provision/__init__.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 1279: plaintext_secrets = pl******** (17 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 508. [HIGH] Secreto en claro (plaintext_secrets)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/provision/__init__.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 2301: plaintext_secrets = pl******** (17 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 509. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/samdb.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 499: password = Pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 510. [HIGH] Secreto en claro (force_password_change_at_next_login_req)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/samdb.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 500: force_password_change_at_next_login_req = Fo*** (5 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 511. [HIGH] Secreto en claro (setpassword)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/samdb.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 520: setpassword = op******** (10 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 512. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/samdb.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 809: password = cn******** (10 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 513. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/samdb.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 846: password = Pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 514. [HIGH] Secreto en claro (env_password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/__init__.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 532: env_password = Pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 515. [HIGH] Secreto en claro (minPwdAge)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/audit_log_dsdb.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 68: minPwdAge = se******** (24 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 516. [HIGH] Secreto en claro (userPassword)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/audit_log_dsdb.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 83: userPassword = US******* (9 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 517. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/audit_log_dsdb.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 131: password = ne******** (15 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 518. [HIGH] Secreto en claro (newpassword)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/audit_log_dsdb.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 133: newpassword = pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 519. [HIGH] Secreto en claro (oldpassword)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/audit_log_dsdb.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 135: oldpassword = US******** (10 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 520. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/audit_log_dsdb.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 173: password = ne******** (15 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 521. [HIGH] Secreto en claro (newpassword)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/audit_log_dsdb.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 176: newpassword = pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 522. [HIGH] Secreto en claro (new_password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/audit_log_dsdb.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 210: new_password = sa******** (33 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 523. [HIGH] Secreto en claro (new_password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/audit_log_dsdb.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 252: new_password = sa******** (33 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 524. [HIGH] Secreto en claro (secret_name)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/audit_log_dsdb.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 417: secret_name = ls******** (12 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 525. [HIGH] Secreto en claro (minPwdAge)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/audit_log_pass_change.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 73: minPwdAge = se******** (24 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 526. [HIGH] Secreto en claro (userPassword)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/audit_log_pass_change.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 91: userPassword = US******* (9 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 527. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/audit_log_pass_change.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 113: password = ne******** (15 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 528. [HIGH] Secreto en claro (newpassword)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/audit_log_pass_change.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 115: newpassword = pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 529. [HIGH] Secreto en claro (oldpassword)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/audit_log_pass_change.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 117: oldpassword = US******** (10 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 530. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/audit_log_pass_change.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 176: password = ne******** (15 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 531. [HIGH] Secreto en claro (newpassword)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/audit_log_pass_change.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 180: newpassword = pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 532. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/audit_log_pass_change.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 217: password = ne******** (15 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 533. [HIGH] Secreto en claro (newpassword)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/audit_log_pass_change.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 220: newpassword = pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 534. [HIGH] Secreto en claro (new_password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/audit_log_pass_change.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 250: new_password = sa******** (33 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 535. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/auth_log.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 1122: password = os******** (11 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 536. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/auth_log.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 1155: password = ba******** (11 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 537. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/auth_log.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 1188: password = os******** (11 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 538. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/auth_log.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 1219: password = os******** (11 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 539. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/auth_log.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 1251: password = ba******** (11 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 540. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/auth_log.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 1283: password = os******** (11 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 541. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/auth_log.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 1315: password = os******** (11 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 542. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/auth_log.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 1349: password = ba******** (11 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 543. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/auth_log.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 1383: password = os******** (11 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 544. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/auth_log.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 1415: password = os******** (11 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 545. [HIGH] Secreto en claro (unicodePwd)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/auth_log_netlogon.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 68: unicodePwd = ut******* (9 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 546. [HIGH] Secreto en claro (unicodePwd)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/auth_log_netlogon_bad_creds.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 71: unicodePwd = ut******* (9 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 547. [HIGH] Secreto en claro (userPassword)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/auth_log_pass_change.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 71: userPassword = US******* (9 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 548. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/auth_log_pass_change.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 97: password = ne******** (15 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 549. [HIGH] Secreto en claro (newpassword)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/auth_log_pass_change.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 99: newpassword = pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 550. [HIGH] Secreto en claro (oldpassword)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/auth_log_pass_change.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 101: oldpassword = US******** (10 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 551. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/auth_log_pass_change.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 123: password = ne******** (11 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 552. [HIGH] Secreto en claro (newpassword)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/auth_log_pass_change.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 127: newpassword = pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 553. [HIGH] Secreto en claro (oldpassword)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/auth_log_pass_change.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 128: oldpassword = US******* (9 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 554. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/auth_log_pass_change.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 155: password = ne******** (15 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 555. [HIGH] Secreto en claro (newpassword)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/auth_log_pass_change.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 159: newpassword = pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 556. [HIGH] Secreto en claro (oldpassword)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/auth_log_pass_change.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 160: oldpassword = US******* (9 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 557. [HIGH] Secreto en claro (unicodePwd)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/auth_log_samlogon.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 90: unicodePwd = ut******* (9 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 558. [HIGH] Secreto en claro (unicodePwd)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/auth_log_winbind.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 159: unicodePwd = ut******* (9 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 559. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/blackbox/bug13653.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 80: password = ki*** (5 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 560. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/blackbox/bug13653.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 174: password = se******** (22 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 561. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/blackbox/mdsearch.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 99: password = os******** (11 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 562. [HIGH] Secreto en claro (self.passwd)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/blackbox/smbcacls.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 32: self.passwd = os******** (11 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 563. [HIGH] Secreto en claro (--fixed-password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/blackbox/traffic_replay.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 27: --fixed-password = tr******** (16 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 564. [HIGH] Secreto en claro (PASSWORD)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/blackbox/traffic_replay.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 29: PASSWORD = os******** (11 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 565. [HIGH] Secreto en claro (password_opt)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/cred_opt.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 28: password_opt = --******** (32 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 566. [HIGH] Secreto en claro (clear_password_opt)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/cred_opt.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 29: clear_password_opt = --******** (14 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 567. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/credentials.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 46: password = S3**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 568. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/credentials.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 57: password = 0l******* (9 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 569. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/credentials.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 120: password = ge**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 570. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/credentials.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 128: password = Se****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 571. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/credentials.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 194: password = pa** (4 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 572. [HIGH] Secreto en claro (passwd_file_name)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/credentials.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 197: passwd_file_name = os******** (25 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 573. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/credentials.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 217: password = pa** (4 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 574. [HIGH] Secreto en claro (passwd_file_name)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/credentials.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 220: passwd_file_name = os******** (25 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 575. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/credentials.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 240: password = pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 576. [HIGH] Secreto en claro (passwd_file_name)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/credentials.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 245: passwd_file_name = os******** (25 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 577. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/dcerpc/binding.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 37: password = sa******** (30 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 578. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/dcerpc/createtrustrelax.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 38: password = sa******** (30 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 579. [HIGH] Secreto en claro (password_blob)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/dcerpc/createtrustrelax.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 88: password_blob = sa******** (27 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 580. [HIGH] Secreto en claro (clear_value.password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/dcerpc/createtrustrelax.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 92: clear_value.password = pa******** (13 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 581. [HIGH] Secreto en claro (s.max_password_age)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/dcerpc/integer.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 167: s.max_password_age = se******** (42 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 582. [HIGH] Secreto en claro (s.max_password_age)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/dcerpc/integer.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 182: s.max_password_age = se******** (24 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 583. [HIGH] Secreto en claro (s.max_password_age)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/dcerpc/integer.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 187: s.max_password_age = -2******** (11 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 584. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/dcerpc/raw_testcase.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 240: password = sa******** (30 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 585. [HIGH] Secreto en claro (self.remote_password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/dcerpc/samr_change_password.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 44: self.remote_password = sa******** (30 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 586. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/dcerpc/samr_change_password.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 143: password = P@****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 587. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/dcerpc/samr_change_password.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 150: password = P@****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 588. [HIGH] Secreto en claro (info.password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/dcerpc/samr_change_password.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 156: info.password = se******** (37 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 589. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/dcerpc/samr_change_password.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 171: password = P@****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 590. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/dcerpc/samr_change_password.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 180: password = P@****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 591. [HIGH] Secreto en claro (info.password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/dcerpc/samr_change_password.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 186: info.password = se******** (37 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 592. [HIGH] Secreto en claro (secrets_path)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/domain_backup.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 156: secrets_path = os******** (24 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 593. [HIGH] Secreto en claro (expect_secrets)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/domain_backup.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 179: expect_secrets = Fa**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 594. [HIGH] Secreto en claro (expect_secrets)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/domain_backup.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 271: expect_secrets = Tr**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 595. [HIGH] Secreto en claro (expect_secrets)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/domain_backup.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 320: expect_secrets = ex******** (15 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 596. [HIGH] Secreto en claro (expect_secrets)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/domain_backup.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 561: expect_secrets = Tr**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 597. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/domain_backup_offline.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 202: password = os******** (11 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 598. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/domain_backup_offline.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 215: password = os******** (11 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 599. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/dsdb.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 55: password = us******* (9 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 600. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/glue.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 36: password = _g******** (32 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 601. [HIGH] Secreto en claro (nMinimumPasswordAge)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/gpo.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 386: nMinimumPasswordAge = 99*** (5 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 602. [HIGH] Secreto en claro (nMinimumPasswordAge)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/gpo.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 786: nMinimumPasswordAge = 99*** (5 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 603. [HIGH] Secreto en claro (minPwdAge)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/group_audit.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 74: minPwdAge = se******** (24 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 604. [HIGH] Secreto en claro (userPassword)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/group_audit.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 88: userPassword = US******* (9 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 605. [HIGH] Secreto en claro (preauth_key)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/krb5/as_req_tests.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 98: preauth_key = se******** (46 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 606. [HIGH] Secreto en claro (preauth_key)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/krb5/as_req_tests.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 138: preauth_key = pr******** (11 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 607. [HIGH] Secreto en claro (preauth_key)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/krb5/fast_tests.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 1344: preauth_key = se******** (34 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 608. [HIGH] Secreto en claro (preauth_key)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/krb5/fast_tests.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 1403: preauth_key = pr******** (11 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 609. [HIGH] Secreto en claro (unicodePwd)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/krb5/kdc_base_test.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 301: unicodePwd = ut****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 610. [HIGH] Secreto en claro (newpassword)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/krb5/kdc_base_test.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 328: newpassword = pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 611. [HIGH] Secreto en claro (pwd)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/krb5/kdc_base_test.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 610: pwd = at******** (29 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 612. [HIGH] Secreto en claro (expired_password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/krb5/kdc_base_test.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 827: expired_password = ex******** (17 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 613. [HIGH] Secreto en claro (allow_missing_password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/krb5/kdc_base_test.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 916: allow_missing_password = al******** (22 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 614. [HIGH] Secreto en claro (allow_missing_password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/krb5/kdc_base_test.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 936: allow_missing_password = al******** (22 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 615. [HIGH] Secreto en claro (allow_missing_password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/krb5/kdc_base_test.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 957: allow_missing_password = al******** (22 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 616. [HIGH] Secreto en claro (preauth_key)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/krb5/kdc_base_test.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 1613: preauth_key = se******** (39 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 617. [HIGH] Secreto en claro (preauth_key)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/krb5/kdc_base_test.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 1644: preauth_key = pr******** (11 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 618. [HIGH] Secreto en claro (preauth_key)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/krb5/kdc_tgs_tests.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 135: preauth_key = se******** (39 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 619. [HIGH] Secreto en claro (preauth_key)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/krb5/kdc_tgs_tests.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 161: preauth_key = pr******** (11 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 620. [HIGH] Secreto en claro (minPwdAge)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/krb5/kpasswd_tests.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 73: minPwdAge = sa******** (21 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 621. [HIGH] Secreto en claro (expired_password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/krb5/kpasswd_tests.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 83: expired_password = ex***** (7 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 622. [HIGH] Secreto en claro (new_password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/krb5/kpasswd_tests.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 354: new_password = pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 623. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/krb5/raw_testcase.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 760: password = se******** (17 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 624. [HIGH] Secreto en claro (allow_missing_password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/krb5/raw_testcase.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 835: allow_missing_password = al******** (22 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 625. [HIGH] Secreto en claro (allow_missing_password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/krb5/raw_testcase.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 869: allow_missing_password = al******** (22 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 626. [HIGH] Secreto en claro (allow_missing_password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/krb5/raw_testcase.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 877: allow_missing_password = al******** (22 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 627. [HIGH] Secreto en claro (allow_missing_password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/krb5/raw_testcase.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 885: allow_missing_password = al******** (22 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 628. [HIGH] Secreto en claro (allow_missing_password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/krb5/raw_testcase.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 893: allow_missing_password = al******** (22 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 629. [HIGH] Secreto en claro (allow_missing_password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/krb5/raw_testcase.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 901: allow_missing_password = al******** (22 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 630. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/krb5/raw_testcase.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 1273: password = cr******** (20 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 631. [HIGH] Secreto en claro (pwd)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/krb5/raw_testcase.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 1275: pwd = pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 632. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/krb5/raw_testcase.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 1304: password = cr******** (20 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 633. [HIGH] Secreto en claro (ChangePasswdDataMS.componentType)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/krb5/rfc4120_pyasn1.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 371: ChangePasswdDataMS.componentType = na******** (21 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 634. [HIGH] Secreto en claro (allow_missing_password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/krb5/simple_tests.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 133: allow_missing_password = Tr*** (5 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 635. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/krb5/test_ccache.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 161: token = se******** (22 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 636. [HIGH] Secreto en claro (token_sids)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/krb5/test_ccache.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 162: token_sids = to******** (10 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 637. [HIGH] Secreto en claro (allow_missing_password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/krb5/test_idmap_nss.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 55: allow_missing_password = al******** (22 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 638. [HIGH] Secreto en claro (allow_missing_password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/krb5/test_idmap_nss.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 64: allow_missing_password = al******** (22 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 639. [HIGH] Secreto en claro (allow_missing_password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/krb5/test_idmap_nss.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 73: allow_missing_password = al******** (22 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 640. [HIGH] Secreto en claro (token_groups)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/krb5/test_ldap.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 126: token_groups = ld******** (11 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 641. [HIGH] Secreto en claro (unicodePwd)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/krb5_credentials.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 105: unicodePwd = ut******* (9 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 642. [HIGH] Secreto en claro (self.password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/ldap_raw.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 163: self.password = sa******** (30 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 643. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/ldap_raw.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 236: password = se******** (21 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 644. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/ldap_spn.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 134: password = sa******* (9 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 645. [HIGH] Secreto en claro (self.password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/ntlm_auth.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 29: self.password = os******** (11 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 646. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/ntlm_auth.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 40: password = se**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 647. [HIGH] Secreto en claro (client_password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/ntlm_auth.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 44: client_password = pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 648. [HIGH] Secreto en claro (server_password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/ntlm_auth.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 47: server_password = pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 649. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/ntlm_auth.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 53: password = se**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 650. [HIGH] Secreto en claro (client_password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/ntlm_auth.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 57: client_password = pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 651. [HIGH] Secreto en claro (server_password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/ntlm_auth.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 60: server_password = pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 652. [HIGH] Secreto en claro (client_password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/ntlm_auth.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 69: client_password = se******** (13 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 653. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/ntlm_auth.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 78: password = se**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 654. [HIGH] Secreto en claro (client_password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/ntlm_auth.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 82: client_password = pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 655. [HIGH] Secreto en claro (client_password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/ntlm_auth_krb5.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 38: client_password = se**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 656. [HIGH] Secreto en claro (client_password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/ntlm_auth_krb5.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 49: client_password = se**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 657. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/pam_winbind.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 28: password = os******** (11 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 658. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/pam_winbind.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 46: password = Wr******** (13 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 659. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/pam_winbind.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 63: password = os******** (11 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 660. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/pam_winbind_chauthtok.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 28: password = os******** (11 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 661. [HIGH] Secreto en claro (newpassword)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/pam_winbind_chauthtok.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 29: newpassword = os******** (11 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 662. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/pam_winbind_warn_pwd_expire.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 28: password = os******** (11 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 663. [HIGH] Secreto en claro (pwdProperties)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/password_hash.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 82: pwdProperties = se******** (28 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 664. [HIGH] Secreto en claro (pwdProperties)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/password_hash.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 130: pwdProperties = se******** (28 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 665. [HIGH] Secreto en claro (userPassword)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/password_hash.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 143: userPassword = US******* (9 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 666. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/password_hash_gpgme.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 131: password = No**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 667. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/password_hash_gpgme.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 154: password = US******** (10 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 668. [HIGH] Secreto en claro (new_password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/password_hash_gpgme.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 165: new_password = sa******** (33 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 669. [HIGH] Secreto en claro (new_password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/password_hash_gpgme.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 173: new_password = sa******** (33 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 670. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/password_hash_gpgme.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 175: password = ne******** (13 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 671. [HIGH] Secreto en claro (new_password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/password_hash_gpgme.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 179: new_password = sa******** (33 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 672. [HIGH] Secreto en claro (new_password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/password_hash_gpgme.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 188: new_password = sa******** (33 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 673. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/password_hash_gpgme.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 190: password = ne******** (13 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 674. [HIGH] Secreto en claro (PASSWORD)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/password_hash_ldap.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 27: PASSWORD = Ad******** (13 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 675. [HIGH] Secreto en claro (minPwdAge)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/password_test.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 40: minPwdAge = sa******** (21 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 676. [HIGH] Secreto en claro (unicodePwd)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/prefork_restart.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 150: unicodePwd = ut******* (9 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 677. [HIGH] Secreto en claro (paths.secrets)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/provision.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 44: paths.secrets = pa** (4 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 678. [HIGH] Secreto en claro (secrets_tdb_path)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/provision.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 61: secrets_tdb_path = os******** (25 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 679. [HIGH] Secreto en claro (paths.secrets)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/provision.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 62: paths.secrets = pa** (4 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 680. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/provision.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 192: password = ge**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 681. [HIGH] Secreto en claro (initial_password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/pso.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 31: initial_password = In******* (9 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 682. [HIGH] Secreto en claro (self.all_old_passwords)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/pso.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 39: self.all_old_passwords = [i******** (18 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 683. [HIGH] Secreto en claro (self.pwd_history)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/pso.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 40: self.pwd_history = [i******** (18 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 684. [HIGH] Secreto en claro (self.pwd_history)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/pso.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 127: self.pwd_history = se******** (28 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 685. [HIGH] Secreto en claro (self.pwd_history)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/pso.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 135: self.pwd_history = [s******** (21 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 686. [HIGH] Secreto en claro (self.password_len)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/pso.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 205: self.password_len = pa******** (12 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 687. [HIGH] Secreto en claro (self.password_age_min)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/pso.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 213: self.password_age_min = pa******** (16 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 688. [HIGH] Secreto en claro (self.password_age_max)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/pso.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 214: self.password_age_max = pa******** (16 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 689. [HIGH] Secreto en claro (pwd)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/py_credentials.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 238: pwd = ne******** (29 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 690. [HIGH] Secreto en claro (pwd.length)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/py_credentials.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 239: pwd.length = pw***** (7 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 691. [HIGH] Secreto en claro (pwd.data)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/py_credentials.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 240: pwd.data = fi**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 692. [HIGH] Secreto en claro (unicodePwd)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/py_credentials.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 277: unicodePwd = ut******* (9 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 693. [HIGH] Secreto en claro (unicodePwd)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/py_credentials.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 304: unicodePwd = ut******* (9 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 694. [HIGH] Secreto en claro (sambaUnicodePwd)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/samba3sam.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 215: sambaUnicodePwd = ge**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 695. [HIGH] Secreto en claro (sambaUnicodePwd)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/samba3sam.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 226: sambaUnicodePwd = ge****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 696. [HIGH] Secreto en claro (sambaUnicodePwd)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/samba3sam.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 234: sambaUnicodePwd = ge****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 697. [HIGH] Secreto en claro (badPwdCount)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/samba3sam.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 622: badPwdCount = x)******** (16 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 698. [HIGH] Secreto en claro (badPwdCount)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/samba3sam.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 758: badPwdCount = x)******** (17 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 699. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/samba_tool/group.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 586: password = se******** (24 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 700. [HIGH] Secreto en claro (min_pwd_len)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/samba_tool/passwordsettings.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 424: min_pwd_len = se******** (27 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 701. [HIGH] Secreto en claro (min_pwd_args)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/samba_tool/passwordsettings.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 430: min_pwd_args = --******** (19 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 702. [HIGH] Secreto en claro (max_pwd_age)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/samba_tool/passwordsettings.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 452: max_pwd_age = se******** (24 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 703. [HIGH] Secreto en claro (max_pwd_args)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/samba_tool/passwordsettings.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 454: max_pwd_args = --******** (17 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 704. [HIGH] Secreto en claro (min_pwd_age)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/samba_tool/passwordsettings.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 465: min_pwd_age = se******** (24 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 705. [HIGH] Secreto en claro (min_pwd_args)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/samba_tool/passwordsettings.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 467: min_pwd_args = --******** (17 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 706. [HIGH] Secreto en claro (min_pwd_args)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/samba_tool/passwordsettings.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 476: min_pwd_args = --******** (17 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 707. [HIGH] Secreto en claro (newpasswd)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/samba_tool/user.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 215: newpasswd = se******** (24 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 708. [HIGH] Secreto en claro (newpasswd)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/samba_tool/user.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 257: newpasswd = se******** (24 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 709. [HIGH] Secreto en claro (unicodePwd)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/samba_tool/user.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 262: unicodePwd = ba******** (45 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 710. [HIGH] Secreto en claro (unicodePwd)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/samba_tool/user.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 283: unicodePwd = ou***** (7 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 711. [HIGH] Secreto en claro (getpassword)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/samba_tool/user.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 304: getpassword = sA******** (14 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 712. [HIGH] Secreto en claro (unicodePwd)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/samba_tool/user.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 306: unicodePwd = ou***** (7 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 713. [HIGH] Secreto en claro (newpasswd)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/samba_tool/user.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 319: newpasswd = se******** (24 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 714. [HIGH] Secreto en claro (pwd_last_set_time)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/samba_tool/user.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 636: pwd_last_set_time = ld******** (36 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 715. [HIGH] Secreto en claro (pwd_expires_time)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/samba_tool/user.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 649: pwd_expires_time = ld******** (35 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 716. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/samba_tool/user.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 1050: password = se******** (24 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 717. [HIGH] Secreto en claro (self.old_min_pwd_age)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/samba_tool/user_check_password_script.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 38: self.old_min_pwd_age = se******** (26 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 718. [HIGH] Secreto en claro (bad_password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/samba_tool/user_check_password_script.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 91: bad_password = os******** (11 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 719. [HIGH] Secreto en claro (good_password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/samba_tool/user_check_password_script.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 92: good_password = ba******** (17 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 720. [HIGH] Secreto en claro (bad_password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/samba_tool/user_check_password_script.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 101: bad_password = us*** (5 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 721. [HIGH] Secreto en claro (good_password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/samba_tool/user_check_password_script.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 102: good_password = ba******** (17 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 722. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/samba_tool/user_virtualCryptSHA.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 74: password = se******** (22 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 723. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/samba_tool/user_virtualCryptSHA_base.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 74: password = se******** (22 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 724. [HIGH] Secreto en claro (self.token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/security.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 31: self.token = se******** (16 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 725. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/security.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 152: token = se******** (16 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 726. [HIGH] Secreto en claro (self.secretsdb)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/tests/upgradeprovision.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 139: self.secretsdb = se******** (26 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 727. [HIGH] Secreto en claro (secrets_db)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/upgrade.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 446: secrets_db = sa******** (23 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 728. [HIGH] Secreto en claro (admin_userdata.nt_passwd)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/upgrade.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 836: admin_userdata.nt_passwd = us******** (30 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 729. [HIGH] Secreto en claro (admin_userdata.lanman_passwd)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/upgrade.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 838: admin_userdata.lanman_passwd = us******** (34 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 730. [HIGH] Secreto en claro (secrets_msg)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/upgradehelpers.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 578: secrets_msg = se******** (40 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 731. [HIGH] Secreto en claro (secrets_msg)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/upgradehelpers.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 621: secrets_msg = se******** (41 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 732. [HIGH] Secreto en claro (nopassword)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/vgp_sudoers_ext.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 61: nopassword = en******** (11 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 733. [HIGH] Secreto en claro (nopassword)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/samba/vgp_sudoers_ext.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 111: nopassword = en******** (11 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 734. [HIGH] Secreto en claro (self.key_password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/urllib3/connection.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 310: self.key_password = ke******** (12 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 735. [HIGH] Secreto en claro (self.key_password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/urllib3/connection.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 344: self.key_password = ke******** (12 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 736. [HIGH] Secreto en claro (key_password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/urllib3/connection.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 415: key_password = se******** (17 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 737. [HIGH] Secreto en claro (self.key_password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/urllib3/connectionpool.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 931: self.key_password = ke******** (12 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 738. [HIGH] Secreto en claro (key_password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/urllib3/connectionpool.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 947: key_password = se******** (17 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 739. [HIGH] Secreto en claro (key_password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/urllib3/connectionpool.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 1003: key_password = se******** (17 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 740. [HIGH] Secreto en claro (Security.kSecImportExportPassphrase)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/urllib3/contrib/_securetransport/bindings.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 320: Security.kSecImportExportPassphrase = CF******** (19 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 741. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/urllib3/contrib/_securetransport/low_level.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 230: password = ba******** (34 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 742. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/urllib3/contrib/pyopenssl.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 466: password = No**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 743. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/urllib3/contrib/pyopenssl.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 470: password = pa******** (16 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 744. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/urllib3/contrib/securetransport.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 874: password = No**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 745. [HIGH] Secreto en claro (self._client_cert_passphrase)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/urllib3/contrib/securetransport.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 877: self._client_cert_passphrase = pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 746. [HIGH] Secreto en claro (proxy_password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/urllib3/contrib/socks.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 102: proxy_password = se******** (20 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 747. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/urllib3/contrib/socks.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 184: password = sp*** (5 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 748. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/urllib3/contrib/socks.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 207: password = pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 749. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/yaml/parser.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 130: token = se******** (16 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 750. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/yaml/parser.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 145: token = se******** (17 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 751. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/yaml/parser.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 167: token = se******** (17 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 752. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/yaml/parser.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 175: token = se******** (16 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 753. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/yaml/parser.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 183: token = se******** (16 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 754. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/yaml/parser.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 193: token = se******** (17 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 755. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/yaml/parser.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 197: token = se******** (16 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 756. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/yaml/parser.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 221: token = se******** (16 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 757. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/yaml/parser.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 275: token = se******** (16 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 758. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/yaml/parser.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 283: token = se******** (16 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 759. [HIGH] Secreto en claro (self.token_number)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/yaml/scanner.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 39: self.token_number = to******** (12 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 760. [HIGH] Secreto en claro (min_token_number)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/yaml/scanner.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 276: min_token_number = ke******** (16 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 761. [HIGH] Secreto en claro (token_number)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/yaml/scanner.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 307: token_number = se******** (34 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 762. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/YoutubeDL.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 144: password = Pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 763. [HIGH] Secreto en claro (videopassword)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/YoutubeDL.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 145: videopassword = Pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 764. [HIGH] Secreto en claro (ap_password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/YoutubeDL.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 148: ap_password = Mu******** (15 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 765. [HIGH] Secreto en claro (self.tokens)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/YoutubeDL.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 1412: self.tokens = to**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 766. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/__init__.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 319: password = op******** (13 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 767. [HIGH] Secreto en claro (videopassword)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/__init__.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 321: videopassword = op******** (18 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 768. [HIGH] Secreto en claro (ap_password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/__init__.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 324: ap_password = op******** (16 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 769. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/abc.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 143: token = se******** (23 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 770. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/adn.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 137: password = se******** (22 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 771. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/adn.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 145: password = pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 772. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/adn.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 173: token = se******** (20 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 773. [HIGH] Secreto en claro (x-player-refresh-token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/adn.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 176: x-player-refresh-token = us*** (5 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 774. [HIGH] Secreto en claro (X-Player-Token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/adn.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 198: X-Player-Token = au******** (13 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 775. [HIGH] Secreto en claro (password_field)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/adobepass.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 26: password_field = pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 776. [HIGH] Secreto en claro (password_field)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/adobepass.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 31: password_field = pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 777. [HIGH] Secreto en claro (password_field)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/adobepass.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 36: password_field = lo******** (13 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 778. [HIGH] Secreto en claro (password_field)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/adobepass.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 41: password_field = Us******** (12 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 779. [HIGH] Secreto en claro (password_field)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/adobepass.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 46: password_field = pa**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 780. [HIGH] Secreto en claro (password_field)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/adobepass.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 51: password_field = Ec******** (13 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 781. [HIGH] Secreto en claro (password_field)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/adobepass.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 56: password_field = j_******** (10 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 782. [HIGH] Secreto en claro (password_field)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/adobepass.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 61: password_field = ID****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 783. [HIGH] Secreto en claro (password_field)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/adobepass.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 66: password_field = ID****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 784. [HIGH] Secreto en claro (authn_token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/adobepass.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 1407: authn_token = re******** (19 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 785. [HIGH] Secreto en claro (_THEPLATFORM_SECRET)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/aenetworks.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 24: _THEPLATFORM_SECRET = s3**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 786. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/afreecatv.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 182: password = se******** (22 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 787. [HIGH] Secreto en claro (szPassword)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/afreecatv.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 190: szPassword = pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 788. [HIGH] Secreto en claro (api_key)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/americastestkitchen.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 84: api_key = jZ******** (64 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 789. [HIGH] Secreto en claro (X-Algolia-API-Key)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/americastestkitchen.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 128: X-Algolia-API-Key = 8d******** (32 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 790. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/animeondemand.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 56: password = se******** (22 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 791. [HIGH] Secreto en claro (csrf_token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/animeondemand.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 109: csrf_token = se******** (23 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 792. [HIGH] Secreto en claro (X-CSRF-Token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/animeondemand.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 161: X-CSRF-Token = cs******** (10 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 793. [HIGH] Secreto en claro (_API_KEY)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/anvato.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 206: _API_KEY = 3h******** (43 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 794. [HIGH] Secreto en claro (access_key)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/anvato.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 349: access_key = an******** (19 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 795. [HIGH] Secreto en claro (access_key)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/anvato.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 353: access_key = An******** (38 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 796. [HIGH] Secreto en claro (access_key)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/anvato.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 379: access_key = se******** (34 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 797. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/atresplayer.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 56: password = se******** (22 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 798. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/atresplayer.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 70: password = pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 799. [HIGH] Secreto en claro (X-Api-Key)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/aws.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 24: X-Api-Key = se******** (17 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 800. [HIGH] Secreto en claro (session_token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/aws.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 26: session_token = aw******** (13 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 801. [HIGH] Secreto en claro (X-API-KEY)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/bandaichannel.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 36: X-API-KEY = at**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 802. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/bbc.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 268: password = se******** (22 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 803. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/bbc.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 279: password = pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 804. [HIGH] Secreto en claro (access_token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/biqle.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 60: access_token = vi******** (16 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 805. [HIGH] Secreto en claro (access_token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/biqle.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 64: access_token = ac******** (12 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 806. [HIGH] Secreto en claro (_TOKEN)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/bitchute.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 104: _TOKEN = zy******** (64 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 807. [HIGH] Secreto en claro (csrfmiddlewaretoken)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/bitchute.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 114: csrfmiddlewaretoken = se******** (11 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 808. [HIGH] Secreto en claro (request_token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/box.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 35: request_token = se******** (36 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 809. [HIGH] Secreto en claro (access_token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/box.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 38: access_token = se******** (20 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 810. [HIGH] Secreto en claro (X-Request-Token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/box.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 43: X-Request-Token = re******** (13 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 811. [HIGH] Secreto en claro (access_token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/box.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 59: access_token = ac******** (12 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 812. [HIGH] Secreto en claro (tve_token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/brightcove.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 662: tve_token = se******** (24 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 813. [HIGH] Secreto en claro (tveToken)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/brightcove.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 670: tveToken = tv******* (9 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 814. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/camtube.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 35: token = se******** (20 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 815. [HIGH] Secreto en claro (secret)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/canalplus.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 90: secret = pq******** (28 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 816. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/canvas.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 65: token = se******** (20 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 817. [HIGH] Secreto en claro (vrtPlayerToken)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/canvas.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 71: vrtPlayerToken = to*** (5 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 818. [HIGH] Secreto en claro (_APIKEY)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/canvas.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 262: _APIKEY = 3_******** (66 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 819. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/canvas.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 269: password = se******** (22 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 820. [HIGH] Secreto en claro (APIKey)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/canvas.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 274: APIKey = se******** (12 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 821. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/canvas.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 277: password = pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 822. [HIGH] Secreto en claro (_TOKEN_URL)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/cbc.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 222: _TOKEN_URL = ht******** (51 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 823. [HIGH] Secreto en claro (_API_KEY)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/cbc.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 223: _API_KEY = 3f******** (36 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 824. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/cbc.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 229: password = pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 825. [HIGH] Secreto en claro (apikey)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/cbc.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 232: apikey = se******** (14 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 826. [HIGH] Secreto en claro (access_token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/cbc.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 234: access_token = re*** (5 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 827. [HIGH] Secreto en claro (access_token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/cbc.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 238: access_token = ac******** (12 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 828. [HIGH] Secreto en claro (apikey)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/cbc.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 239: apikey = se******** (13 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 829. [HIGH] Secreto en claro (X-Clearleap-DeviceToken)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/cbc.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 251: X-Clearleap-DeviceToken = se******** (18 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 830. [HIGH] Secreto en claro (self._device_token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/cbc.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 269: self._device_token = de******** (11 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 831. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/cbc.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 287: password = se******** (22 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 832. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/clyp.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 29: token = b0******** (32 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 833. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/clyp.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 48: token = qs***** (7 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 834. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/common.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 1037: password = in***** (7 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 835. [HIGH] Secreto en claro (password_option)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/common.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 1047: password_option = pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 836. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/common.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 1064: password = do******** (34 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 837. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/common.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 1066: password = se******** (41 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 838. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/crunchyroll.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 56: password = se******** (22 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 839. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/curiositystream.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 38: password = se******** (22 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 840. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/curiositystream.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 44: password = pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 841. [HIGH] Secreto en claro (self._auth_token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/curiositystream.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 47: self._auth_token = re***** (7 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 842. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/dailymotion.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 51: token = se******** (30 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 843. [HIGH] Secreto en claro (client_secret)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/dailymotion.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 55: client_secret = ee******** (40 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 844. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/dailymotion.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 57: password = se******** (22 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 845. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/dailymotion.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 61: password = pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 846. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/dailymotion.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 67: token = se******** (20 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 847. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/dailymotion.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 217: password = se******** (28 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 848. [HIGH] Secreto en claro (token_el)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/dfb.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 38: token_el = st******** (24 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 849. [HIGH] Secreto en claro (access_token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/discovery.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 76: access_token = au******** (17 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 850. [HIGH] Secreto en claro (access_token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/discovery.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 79: access_token = se******** (20 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 851. [HIGH] Secreto en claro (gorilla.csrf.Token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/einthusan.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 74: gorilla.csrf.Token = pa***** (7 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 852. [HIGH] Secreto en claro (token_data)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/eitb.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 63: token_data = se******** (20 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 853. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/eitb.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 66: token = to******** (15 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 854. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/eroprofile.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 49: password = pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 855. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/facebook.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 315: password = se******** (22 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 856. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/fc2.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 49: password = se******** (22 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 857. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/fc2.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 56: password = pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 858. [HIGH] Secreto en claro (secret)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/flickr.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 53: secret = No**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 859. [HIGH] Secreto en claro (api_key)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/flickr.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 57: api_key = ap***** (7 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 860. [HIGH] Secreto en claro (api_key)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/flickr.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 71: api_key = se******** (20 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 861. [HIGH] Secreto en claro (token_url)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/fourtube.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 26: token_url = ht******** (24 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 862. [HIGH] Secreto en claro (tokens)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/fourtube.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 30: tokens = se******** (29 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 863. [HIGH] Secreto en claro (_API_KEY)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/fox.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 55: _API_KEY = ab******** (32 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 864. [HIGH] Secreto en claro (X-Api-Key)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/fox.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 60: X-Api-Key = se******** (13 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 865. [HIGH] Secreto en claro (self._access_token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/fox.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 88: self._access_token = se******** (15 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 866. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/frontendmasters.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 46: password = pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 867. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/funimation.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 61: password = se******** (22 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 868. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/funimation.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 69: password = pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 869. [HIGH] Secreto en claro (self._TOKEN)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/funimation.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 71: self._TOKEN = da*** (5 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 870. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/gaia.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 64: password = se******** (22 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 871. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/gaia.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 71: password = pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 872. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/gdcvault.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 129: password = se******** (22 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 873. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/gdcvault.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 140: password = pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 874. [HIGH] Secreto en claro (embed_token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/generic.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 2717: embed_token = se******** (19 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 875. [HIGH] Secreto en claro (embed_token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/generic.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 2723: embed_token = em******** (11 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 876. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/globo.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 70: password = se******** (22 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 877. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/globo.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 79: password = pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 878. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/go.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 236: token = au** (4 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 879. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/hidive.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 41: password = se******** (22 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 880. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/hidive.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 52: Password = pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 881. [HIGH] Secreto en claro (self._USER_TOKEN)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/hotstar.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 140: self._USER_TOKEN = se******** (18 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 882. [HIGH] Secreto en claro (X-HS-UserToken)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/hotstar.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 154: X-HS-UserToken = se******** (16 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 883. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/hrti.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 69: password = se******** (22 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 884. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/hrti.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 76: password = pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 885. [HIGH] Secreto en claro (self._token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/hrti.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 95: self._token = au******** (10 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 886. [HIGH] Secreto en claro (TOKEN)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/hrti.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 150: TOKEN = se******** (12 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 887. [HIGH] Secreto en claro (_API_KEY)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/imggaming.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 19: _API_KEY = 85******** (36 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 888. [HIGH] Secreto en claro (x-api-key)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/imggaming.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 28: x-api-key = se******** (13 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 889. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/imggaming.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 31: password = se******** (22 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 890. [HIGH] Secreto en claro (secret)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/imggaming.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 41: secret = pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 891. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/indavideo.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 95: token = fi******** (30 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 892. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/indavideo.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 98: token = to***** (7 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 893. [HIGH] Secreto en claro (csrf_token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/instagram.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 299: csrf_token = da*** (5 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 894. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/iqiyi.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 242: password = se******** (22 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 895. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/iqiyi.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 262: token = da*** (5 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 896. [HIGH] Secreto en claro (token_doc)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/laola1tv.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 42: token_doc = se******** (19 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 897. [HIGH] Secreto en claro (token_url)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/laola1tv.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 105: token_url = se******** (41 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 898. [HIGH] Secreto en claro (token_url)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/laola1tv.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 155: token_url = se******** (24 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 899. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/lecturio.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 29: password = se******** (22 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 900. [HIGH] Secreto en claro (Csrf-Token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/linkedin.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 36: Csrf-Token = se******** (27 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 901. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/linkedin.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 50: password = se******** (22 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 902. [HIGH] Secreto en claro (session_password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/linkedin.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 62: session_password = pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 903. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/linuxacademy.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 73: password = se******** (22 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 904. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/linuxacademy.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 107: password = pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 905. [HIGH] Secreto en claro (access_token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/linuxacademy.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 140: access_token = se******** (19 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 906. [HIGH] Secreto en claro (access_token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/linuxacademy.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 144: access_token = se******** (17 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 907. [HIGH] Secreto en claro (_PASSWORD_URL)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/lynda.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 19: _PASSWORD_URL = ht******** (37 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 908. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/lynda.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 59: password = se******** (22 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 909. [HIGH] Secreto en claro (password_form)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/lynda.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 81: password_form = si******** (12 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 910. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/lynda.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 83: password = pa******* (9 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 911. [HIGH] Secreto en claro (mv_token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/manyvids.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 57: mv_token = se******** (19 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 912. [HIGH] Secreto en claro (mvtoken)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/manyvids.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 66: mvtoken = mv****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 913. [HIGH] Secreto en claro (anti_forgery_token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/mediasite.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 289: anti_forgery_token = se******** (19 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 914. [HIGH] Secreto en claro (X-CSRFToken)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/medici.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 42: X-CSRFToken = se******** (23 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 915. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/minds.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 19: token = se******** (31 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 916. [HIGH] Secreto en claro (X-XSRF-TOKEN)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/minds.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 23: X-XSRF-TOKEN = to******** (11 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 917. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/mnet.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 60: token = cd******** (13 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 918. [HIGH] Secreto en claro (_API_KEY)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/moevideo.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 20: _API_KEY = tV******* (9 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 919. [HIGH] Secreto en claro (_API_KEY)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/nationalgeographic.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 82: _API_KEY = 23******** (32 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 920. [HIGH] Secreto en claro (accessToken)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/nba.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 274: accessToken = in******** (41 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 921. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/nbc.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 264: token = se******** (27 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 922. [HIGH] Secreto en claro (tokenized_url)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/nbc.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 265: tokenized_url = se******** (20 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 923. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/nbc.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 275: token = ba******** (41 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 924. [HIGH] Secreto en claro (media_token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/nbc.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 508: media_token = se******** (24 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 925. [HIGH] Secreto en claro (mediaToken)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/nbc.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 513: mediaToken = ba******** (38 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 926. [HIGH] Secreto en claro (secret)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/nexx.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 351: secret = re***** (7 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 927. [HIGH] Secreto en claro (secret)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/nexx.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 352: secret = se******** (20 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 928. [HIGH] Secreto en claro (request_token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/nexx.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 358: request_token = ha******** (12 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 929. [HIGH] Secreto en claro (X-Request-Token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/nexx.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 374: X-Request-Token = re******** (13 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 930. [HIGH] Secreto en claro (apikey)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/nhk.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 21: apikey = EJ******** (32 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 931. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/niconico.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 169: password = se******** (22 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 932. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/niconico.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 178: password = pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 933. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/niconico.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 253: token = se******** (17 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 934. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/njpwworld.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 50: password = se******** (22 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 935. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/npo.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 187: token = se******** (20 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 936. [HIGH] Secreto en claro (_token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/npo.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 201: _token = to*** (5 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 937. [HIGH] Secreto en claro (player_token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/npo.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 204: player_token = pl***** (7 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 938. [HIGH] Secreto en claro (tokenId)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/npo.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 216: tokenId = pl******** (12 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 939. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/npo.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 323: token = se******** (25 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 940. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/npo.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 341: token = to*** (5 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 941. [HIGH] Secreto en claro (apiKey)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/npr.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 66: apiKey = MD******** (37 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 942. [HIGH] Secreto en claro (embed_token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/ooyala.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 26: embed_token = No**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 943. [HIGH] Secreto en claro (embedToken)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/ooyala.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 38: embedToken = em******** (11 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 944. [HIGH] Secreto en claro (embed_token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/ooyala.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 171: embed_token = sm******** (18 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 945. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/packtpub.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 52: password = se******** (22 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 946. [HIGH] Secreto en claro (self._TOKEN)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/packtpub.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 56: self._TOKEN = se******** (20 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 947. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/packtpub.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 60: password = pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 948. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/patreon.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 72: password = se******** (22 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 949. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/patreon.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 79: password = pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 950. [HIGH] Secreto en claro (auth_token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/performgroup.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 37: auth_token = re******** (25 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 951. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/periscope.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 106: token = se******** (19 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 952. [HIGH] Secreto en claro (app_token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/piksel.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 90: app_token = se******** (20 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 953. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/platzi.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 29: password = se******** (22 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 954. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/platzi.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 40: password = pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 955. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/playplustv.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 43: password = se******** (22 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 956. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/playplustv.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 50: password = pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 957. [HIGH] Secreto en claro (self._token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/playplustv.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 56: self._token = se******** (23 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 958. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/pluralsight.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 168: password = se******** (22 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 959. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/pluralsight.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 179: Password = pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 960. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/pornhub.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 75: password = se******** (40 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 961. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/pornhub.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 96: password = pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 962. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/pornotube.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 31: token = se******** (20 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 963. [HIGH] Secreto en claro (access_token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/prosiebensat1.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 31: access_token = se******** (11 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 964. [HIGH] Secreto en claro (client_token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/prosiebensat1.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 48: client_token = sh******** (35 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 965. [HIGH] Secreto en claro (server_token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/prosiebensat1.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 54: server_token = pr******** (14 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 966. [HIGH] Secreto en claro (client_token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/prosiebensat1.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 59: client_token = sh******** (12 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 967. [HIGH] Secreto en claro (server_token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/prosiebensat1.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 61: server_token = se******** (12 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 968. [HIGH] Secreto en claro (access_token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/prosiebensat1.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 88: access_token = se******** (11 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 969. [HIGH] Secreto en claro (access_token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/prosiebensat1.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 106: access_token = se******** (11 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 970. [HIGH] Secreto en claro (_TOKEN)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/prosiebensat1.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 381: _TOKEN = pr******* (9 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 971. [HIGH] Secreto en claro (_TOKEN)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/puls4.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 32: _TOKEN = pu*** (5 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 972. [HIGH] Secreto en claro (csrf_token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/raywenderlich.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 110: csrf_token = se******** (23 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 973. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/redbulltv.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 67: token = se****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 974. [HIGH] Secreto en claro (API-KEY)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/redbulltv.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 138: API-KEY = e9******** (32 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 975. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/roosterteeth.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 56: password = se******** (22 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 976. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/roosterteeth.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 67: password = pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 977. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/safari.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 32: password = se******** (22 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 978. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/safari.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 57: password = pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 979. [HIGH] Secreto en claro (_AWS_API_KEY)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/scrippsnetworks.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 52: _AWS_API_KEY = E7******** (40 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 980. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/scrippsnetworks.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 64: token = se******** (20 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 981. [HIGH] Secreto en claro (WebIdentityToken)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/scrippsnetworks.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 82: WebIdentityToken = to*** (5 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 982. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/scte.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 21: password = se******** (22 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 983. [HIGH] Secreto en claro (signInPassword)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/scte.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 40: signInPassword = pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 984. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/servus.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 66: token = se******** (20 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 985. [HIGH] Secreto en claro (access_token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/servus.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 73: access_token = to**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 986. [HIGH] Secreto en claro (token_type)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/servus.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 74: token_type = to******** (10 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 987. [HIGH] Secreto en claro (_AWS_API_KEY)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/shahid.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 23: _AWS_API_KEY = 2R******** (40 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 988. [HIGH] Secreto en claro (access_key)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/shahid.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 42: access_key = AK******** (20 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 989. [HIGH] Secreto en claro (secret_key)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/shahid.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 43: secret_key = 4W******** (40 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 990. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/shahid.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 83: password = se******** (22 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 991. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/shahid.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 92: password = pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 992. [HIGH] Secreto en claro (apiKey)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/shahid.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 140: apiKey = sh******** (12 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 993. [HIGH] Secreto en claro (embed_token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/sky.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 36: embed_token = se******** (28 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 994. [HIGH] Secreto en claro (embed_token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/sky.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 40: embed_token = em******** (13 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 995. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/skyit.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 77: token = to*** (5 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 996. [HIGH] Secreto en claro (self._TOKEN)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/sonyliv.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 72: self._TOKEN = se******** (15 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 997. [HIGH] Secreto en claro (secret_token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/soundcloud.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 38: secret_token = s-***** (7 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 998. [HIGH] Secreto en claro (secret_token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/soundcloud.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 52: secret_token = qu******** (10 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 999. [HIGH] Secreto en claro (secret_token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/soundcloud.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 54: secret_token = se******** (17 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1000. [HIGH] Secreto en claro (secret_token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/soundcloud.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 143: secret_token = s-***** (7 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1001. [HIGH] Secreto en claro (secret_token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/soundcloud.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 318: secret_token = No**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1002. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/soundcloud.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 479: token = mo******** (11 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1003. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/soundcloud.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 484: token = mo******** (11 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1004. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/soundcloud.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 496: token = No**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1005. [HIGH] Secreto en claro (playlistSecretToken)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/soundcloud.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 505: playlistSecretToken = to*** (5 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1006. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/soundcloud.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 545: token = mo******** (11 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1007. [HIGH] Secreto en claro (self._ACCESS_TOKEN)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/spotify.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 28: self._ACCESS_TOKEN = se******** (20 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1008. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/srgssr.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 53: token = se******** (20 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1009. [HIGH] Secreto en claro (api_key)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/streamcz.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 18: api_key = fb******** (32 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1010. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/stretchinternet.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 28: token = as** (4 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1011. [HIGH] Secreto en claro (content_token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/tdslifeway.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 11: content_token = 46******** (569 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1012. [HIGH] Secreto en claro (v1.upskillcourses.com)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/teachable.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 24: v1.upskillcourses.com = up***** (7 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1013. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/teachable.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 43: password = se******** (21 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1014. [HIGH] Secreto en claro (accessToken)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/teamcoco.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 162: accessToken = re***** (7 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1015. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/teamtreehouse.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 55: password = se******** (22 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1016. [HIGH] Secreto en claro (secure_token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/telewebion.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 28: secure_token = se******** (23 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1017. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/tennistv.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 35: password = se******** (22 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1018. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/tennistv.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 41: Password = pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1019. [HIGH] Secreto en claro (self._session_token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/tennistv.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 63: self._session_token = lo******** (13 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1020. [HIGH] Secreto en claro (api_key)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/thisoldhouse.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 39: api_key = hs******** (64 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1021. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/toutv.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 44: password = se******** (22 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1022. [HIGH] Secreto en claro (self._access_token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/toutv.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 48: self._access_token = se******** (20 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1023. [HIGH] Secreto en claro (ClientSecret)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/toutv.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 52: ClientSecret = 34******** (36 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1024. [HIGH] Secreto en claro (Password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/toutv.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 54: Password = pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1025. [HIGH] Secreto en claro (api_key)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/trunews.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 22: api_key = X5******** (64 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1026. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/tubitv.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 52: password = se******** (22 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1027. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/tubitv.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 58: password = pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1028. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/tumblr.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 110: password = se******** (22 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1029. [HIGH] Secreto en claro (custom_tokenizer_query)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/turner.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 29: custom_tokenizer_query = No**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1030. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/turner.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 31: token = se******** (45 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1031. [HIGH] Secreto en claro (self._TOKEN)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/tver.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 37: self._TOKEN = se******** (20 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1032. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/tver.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 44: token = se******** (14 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1033. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/tvplayer.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 43: token = se******** (19 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1034. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/twentythreevideo.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 25: token = f0******** (65 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1035. [HIGH] Secreto en claro (video_password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/twitcasting.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 62: video_password = se******** (28 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1036. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/twitcasting.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 66: password = vi******** (14 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1037. [HIGH] Secreto en claro (VideoAccessToken_Clip)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/twitch.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 52: VideoAccessToken_Clip = 36******** (64 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1038. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/twitch.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 61: password = se******** (22 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1039. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/twitch.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 112: password = pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1040. [HIGH] Secreto en claro (tfa_token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/twitch.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 122: tfa_token = se******** (19 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1041. [HIGH] Secreto en claro (authy_token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/twitch.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 124: authy_token = tf******* (9 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1042. [HIGH] Secreto en claro (access_token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/twitch.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 333: access_token = se******** (34 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1043. [HIGH] Secreto en claro (access_token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/twitch.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 798: access_token = se******** (28 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1044. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/twitch.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 800: token = ac******** (13 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1045. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/twitch.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 812: token = to******** (13 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1046. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/twitch.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 912: token = cl*** (5 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1047. [HIGH] Secreto en claro (self._GUEST_TOKEN)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/twitter.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 87: self._GUEST_TOKEN = se******** (20 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1048. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/udemy.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 175: password = se******** (22 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1049. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/udemy.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 195: password = pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1050. [HIGH] Secreto en claro (secret)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/viddler.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 60: secret = 34****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1051. [HIGH] Secreto en claro (secret)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/viddler.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 78: secret = re******** (24 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1052. [HIGH] Secreto en claro (_STATIC_SECRET)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/videa.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 65: _STATIC_SECRET = xH******** (63 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1053. [HIGH] Secreto en claro (self._api_key)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/vidio.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 47: self._api_key = se******** (20 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1054. [HIGH] Secreto en claro (X-API-KEY)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/vidio.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 55: X-API-KEY = se******** (13 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1055. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/vier.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 115: password = se******** (22 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1056. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/viewlift.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 36: token = se******** (22 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1057. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/viewlift.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 39: password = se******** (40 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1058. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/viewlift.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 45: password = pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1059. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/viewlift.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 51: token = re*** (5 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1060. [HIGH] Secreto en claro (_APP_SECRET)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/viki.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 35: _APP_SECRET = MM******** (57 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1061. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/viki.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 101: password = se******** (22 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1062. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/viki.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 107: password = pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1063. [HIGH] Secreto en claro (self._token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/viki.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 114: self._token = lo******** (10 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1064. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/vimeo.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 46: password = se******** (22 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1065. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/vimeo.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 57: password = pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1066. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/vimeo.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 59: token = to*** (5 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1067. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/vimeo.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 77: password = se******** (28 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1068. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/vimeo.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 92: password = pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1069. [HIGH] Secreto en claro (token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/vimeo.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 93: token = to*** (5 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1070. [HIGH] Secreto en claro (videopassword)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/vimeo.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 365: videopassword = yo******** (10 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1071. [HIGH] Secreto en claro (videopassword)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/vimeo.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 495: videopassword = yo******** (10 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1072. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/vimeo.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 562: password = se******** (26 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1073. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/vimeo.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 564: password = ba******** (35 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1074. [HIGH] Secreto en claro (self._auth_token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/viu.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 32: self._auth_token = vi******** (20 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1075. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/vk.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 35: password = se******** (22 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1076. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/vlive.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 81: password = se******** (22 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1077. [HIGH] Secreto en claro (pwd)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/vlive.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 99: pwd = pa******** (10 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1078. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/vrv.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 128: password = se******** (22 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1079. [HIGH] Secreto en claro (token_credentials)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/vrv.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 132: token_credentials = se******** (15 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1080. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/vrv.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 135: password = pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1081. [HIGH] Secreto en claro (self._TOKEN)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/vrv.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 137: self._TOKEN = to******** (18 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1082. [HIGH] Secreto en claro (self._TOKEN_SECRET)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/vrv.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 138: self._TOKEN_SECRET = to******** (18 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1083. [HIGH] Secreto en claro (x-api-key)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/vtm.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 49: x-api-key = da******** (30 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1084. [HIGH] Secreto en claro (apikey)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/watchbox.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 91: apikey = hb*** (5 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1085. [HIGH] Secreto en claro (videopassword)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/youku.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 89: videopassword = 10**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1086. [HIGH] Secreto en claro (video_password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/youku.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 163: video_password = se******** (28 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1087. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/youtube.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 76: password = se******** (22 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1088. [HIGH] Secreto en claro (ctoken)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/youtube.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 2501: ctoken = co******** (12 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1089. [HIGH] Secreto en claro (identity_token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/youtube.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 2621: identity_token = se******** (34 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1090. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/zattoo.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 28: password = se******** (22 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1091. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/zattoo.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 39: password = pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1092. [HIGH] Secreto en claro (app_token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/zattoo.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 57: app_token = se******** (24 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1093. [HIGH] Secreto en claro (client_app_token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/zattoo.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 67: client_app_token = ap******* (9 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1094. [HIGH] Secreto en claro (url_token)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/zhihu.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 54: url_token = au******** (11 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1095. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/zoom.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 38: password = se******** (28 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1096. [HIGH] Secreto en claro (passwd)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/zoom.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 47: passwd = pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1097. [HIGH] Secreto en claro (api_key)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/extractor/zype.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 22: api_key = jZ******** (102 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1098. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/socks.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 116: password = No**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1099. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/lib/python3/dist-packages/youtube_dl/socks.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 203: password = se******** (28 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1100. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/share/doc/netplan/examples/dhcp_wired8021x.yaml`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 11: password = ha******** (12 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1101. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/share/doc/netplan/examples/modem.yaml`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 9: password = CI******* (9 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1102. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/share/doc/netplan/examples/wpa_enterprise.yaml`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 12: password = v3******** (10 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1103. [HIGH] Secreto en claro (client-key-password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/share/doc/netplan/examples/wpa_enterprise.yaml`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 22: client-key-password = d3******** (17 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1104. [HIGH] Secreto en claro (tokens)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/share/doc/python3-yaml/examples/yaml-highlight/yaml_hl.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 60: tokens = ya******** (16 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1105. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/share/doc/wpasupplicant/examples/ieee8021x.conf`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 11: password = pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1106. [HIGH] Secreto en claro (psk)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/share/doc/wpasupplicant/examples/wpa-psk-tkip.conf`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 11: psk = se**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1107. [HIGH] Secreto en claro (private_key_passwd)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/share/doc/wpasupplicant/examples/wpa2-eap-ccmp.conf`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 14: private_key_passwd = PK** (4 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1108. [HIGH] Secreto en claro (psk)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/share/doc/wpasupplicant/examples/wpa_supplicant.conf`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 1681: psk = ve** (4 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1109. [HIGH] Secreto en claro (psk)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/share/doc/wpasupplicant/examples/wpa_supplicant.conf`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 1690: psk = ve** (4 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1110. [HIGH] Secreto en claro (psk)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/share/doc/wpasupplicant/examples/wpa_supplicant.conf`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 1701: psk = 06******** (64 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1111. [HIGH] Secreto en claro (private_key_passwd)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/share/doc/wpasupplicant/examples/wpa_supplicant.conf`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 1729: private_key_passwd = pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1112. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/share/doc/wpasupplicant/examples/wpa_supplicant.conf`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 1740: password = fo**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1113. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/share/doc/wpasupplicant/examples/wpa_supplicant.conf`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 1755: password = fo**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1114. [HIGH] Secreto en claro (password)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/share/doc/wpasupplicant/examples/wpa_supplicant.conf`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 1768: password = fo**** (6 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1115. [HIGH] Secreto en claro (private_key2_passwd)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/share/doc/wpasupplicant/examples/wpa_supplicant.conf`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 1787: private_key2_passwd = pa****** (8 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1116. [HIGH] Secreto en claro (psk)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/share/doc/wpasupplicant/examples/wpa_supplicant.conf`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 1800: psk = 06******** (64 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1117. [HIGH] Secreto en claro (psk)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/share/doc/wpasupplicant/examples/wpa_supplicant.conf`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 1807: psk = 00******** (64 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1118. [HIGH] Secreto en claro (acoustid.api_key)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/share/grilo-plugins/grl-lua-factory/grl-acoustid.lua`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 60: acoustid.api_key = co******** (15 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1119. [HIGH] Secreto en claro (api-key)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/share/grilo-plugins/grl-lua-factory/grl-guardianvideos.lua`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 24: api-key = rp******** (68 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1120. [HIGH] Secreto en claro (self.api_key)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/share/grilo-plugins/grl-lua-factory/grl-guardianvideos.lua`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 51: self.api_key = co******** (15 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1121. [HIGH] Secreto en claro (theaudiodb.api_key)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/usr/share/grilo-plugins/grl-lua-factory/grl-theaudiodb-cover.lua`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 66: theaudiodb.api_key = co******** (15 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1122. [HIGH] Secreto en claro (passwd)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/var/lib/dpkg/info/libnss-systemd:arm64.postinst`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 28: passwd = \s******** (24 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1123. [HIGH] Secreto en claro (base-passwd)

- **Regla:** M3-CRED-002 · **Módulo:** M3 · **CWE:** CWE-798
- **Ruta:** `/var/log/bootstrap.log`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Hay una credencial escrita en claro en el firmware. Es la misma en todas las unidades y cualquiera que descargue el firmware puede leerla.

**Evidencia:**

```text
línea 122: base-passwd = de******** (10 caracteres)
```

**Recomendación:** Eliminar la credencial del firmware. Si es necesaria, generarla en el primer arranque y guardarla por dispositivo.

### 1124. [HIGH] Clave privada embebida (OPENSSH PRIVATE KEY)

- **Regla:** M3-KEY-001 · **Módulo:** M3 · **CWE:** CWE-321
- **Ruta:** `/etc/ssh/ssh_host_ecdsa_key`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

La clave privada va dentro del firmware, así que es la misma en todas las unidades y cualquiera que descargue el firmware la tiene. Si es una clave de host SSH, todas las consolas comparten identidad y se puede suplantar a cualquiera de ellas (man-in-the-middle).

**Evidencia:**

```text
-----BEGIN OPENSSH PRIVATE KEY-----
```

**Recomendación:** Eliminar la clave del firmware y generar claves únicas en el primer arranque.

### 1125. [HIGH] Clave privada embebida (OPENSSH PRIVATE KEY)

- **Regla:** M3-KEY-001 · **Módulo:** M3 · **CWE:** CWE-321
- **Ruta:** `/etc/ssh/ssh_host_ed25519_key`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

La clave privada va dentro del firmware, así que es la misma en todas las unidades y cualquiera que descargue el firmware la tiene. Si es una clave de host SSH, todas las consolas comparten identidad y se puede suplantar a cualquiera de ellas (man-in-the-middle).

**Evidencia:**

```text
-----BEGIN OPENSSH PRIVATE KEY-----
```

**Recomendación:** Eliminar la clave del firmware y generar claves únicas en el primer arranque.

### 1126. [HIGH] Clave privada embebida (OPENSSH PRIVATE KEY)

- **Regla:** M3-KEY-001 · **Módulo:** M3 · **CWE:** CWE-321
- **Ruta:** `/etc/ssh/ssh_host_rsa_key`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

La clave privada va dentro del firmware, así que es la misma en todas las unidades y cualquiera que descargue el firmware la tiene. Si es una clave de host SSH, todas las consolas comparten identidad y se puede suplantar a cualquiera de ellas (man-in-the-middle).

**Evidencia:**

```text
-----BEGIN OPENSSH PRIVATE KEY-----
```

**Recomendación:** Eliminar la clave del firmware y generar claves únicas en el primer arranque.

### 1127. [HIGH] Clave privada embebida (OPENSSH PRIVATE KEY)

- **Regla:** M3-KEY-001 · **Módulo:** M3 · **CWE:** CWE-321
- **Ruta:** `/usr/bin/ssh`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

La clave privada va dentro del firmware, así que es la misma en todas las unidades y cualquiera que descargue el firmware la tiene. Si es una clave de host SSH, todas las consolas comparten identidad y se puede suplantar a cualquiera de ellas (man-in-the-middle).

**Evidencia:**

```text
-----BEGIN OPENSSH PRIVATE KEY-----
```

**Recomendación:** Eliminar la clave del firmware y generar claves únicas en el primer arranque.

### 1128. [HIGH] Clave privada embebida (OPENSSH PRIVATE KEY)

- **Regla:** M3-KEY-001 · **Módulo:** M3 · **CWE:** CWE-321
- **Ruta:** `/usr/bin/ssh-add`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

La clave privada va dentro del firmware, así que es la misma en todas las unidades y cualquiera que descargue el firmware la tiene. Si es una clave de host SSH, todas las consolas comparten identidad y se puede suplantar a cualquiera de ellas (man-in-the-middle).

**Evidencia:**

```text
-----BEGIN OPENSSH PRIVATE KEY-----
```

**Recomendación:** Eliminar la clave del firmware y generar claves únicas en el primer arranque.

### 1129. [HIGH] Clave privada embebida (OPENSSH PRIVATE KEY)

- **Regla:** M3-KEY-001 · **Módulo:** M3 · **CWE:** CWE-321
- **Ruta:** `/usr/bin/ssh-keygen`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

La clave privada va dentro del firmware, así que es la misma en todas las unidades y cualquiera que descargue el firmware la tiene. Si es una clave de host SSH, todas las consolas comparten identidad y se puede suplantar a cualquiera de ellas (man-in-the-middle).

**Evidencia:**

```text
-----BEGIN OPENSSH PRIVATE KEY-----
```

**Recomendación:** Eliminar la clave del firmware y generar claves únicas en el primer arranque.

### 1130. [HIGH] Clave privada embebida (DSA PRIVATE KEY, ENCRYPTED PRIVATE KEY, PRIVATE KEY, RSA PRIVATE KEY, TSS2 PRIVATE KEY)

- **Regla:** M3-KEY-001 · **Módulo:** M3 · **CWE:** CWE-321
- **Ruta:** `/usr/lib/NetworkManager/nm-initrd-generator`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

La clave privada va dentro del firmware, así que es la misma en todas las unidades y cualquiera que descargue el firmware la tiene.

**Evidencia:**

```text
-----BEGIN DSA PRIVATE KEY----- / -----BEGIN ENCRYPTED PRIVATE KEY----- / -----BEGIN PRIVATE KEY----- / -----BEGIN RSA PRIVATE KEY----- / -----BEGIN TSS2 PRIVATE KEY-----
```

**Recomendación:** Eliminar la clave del firmware y generar claves únicas en el primer arranque.

### 1131. [HIGH] Clave privada embebida (DSA PRIVATE KEY, EC PRIVATE KEY, PRIVATE KEY, RSA PRIVATE KEY)

- **Regla:** M3-KEY-001 · **Módulo:** M3 · **CWE:** CWE-321
- **Ruta:** `/usr/lib/aarch64-linux-gnu/libgnutls.so.30.31.0`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

La clave privada va dentro del firmware, así que es la misma en todas las unidades y cualquiera que descargue el firmware la tiene.

**Evidencia:**

```text
-----BEGIN DSA PRIVATE KEY----- / -----BEGIN EC PRIVATE KEY----- / -----BEGIN PRIVATE KEY----- / -----BEGIN RSA PRIVATE KEY-----
```

**Recomendación:** Eliminar la clave del firmware y generar claves únicas en el primer arranque.

### 1132. [HIGH] Clave privada embebida (DSA PRIVATE KEY, ENCRYPTED PRIVATE KEY, PRIVATE KEY, RSA PRIVATE KEY, TSS2 PRIVATE KEY)

- **Regla:** M3-KEY-001 · **Módulo:** M3 · **CWE:** CWE-321
- **Ruta:** `/usr/lib/aarch64-linux-gnu/libnm.so.0.1.0`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

La clave privada va dentro del firmware, así que es la misma en todas las unidades y cualquiera que descargue el firmware la tiene.

**Evidencia:**

```text
-----BEGIN DSA PRIVATE KEY----- / -----BEGIN ENCRYPTED PRIVATE KEY----- / -----BEGIN PRIVATE KEY----- / -----BEGIN RSA PRIVATE KEY----- / -----BEGIN TSS2 PRIVATE KEY-----
```

**Recomendación:** Eliminar la clave del firmware y generar claves únicas en el primer arranque.

### 1133. [HIGH] Clave privada embebida (OPENSSH PRIVATE KEY)

- **Regla:** M3-KEY-001 · **Módulo:** M3 · **CWE:** CWE-321
- **Ruta:** `/usr/lib/aarch64-linux-gnu/libssh.so.4.8.7`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

La clave privada va dentro del firmware, así que es la misma en todas las unidades y cualquiera que descargue el firmware la tiene. Si es una clave de host SSH, todas las consolas comparten identidad y se puede suplantar a cualquiera de ellas (man-in-the-middle).

**Evidencia:**

```text
-----BEGIN OPENSSH PRIVATE KEY-----
```

**Recomendación:** Eliminar la clave del firmware y generar claves únicas en el primer arranque.

### 1134. [HIGH] Clave privada embebida (OPENSSH PRIVATE KEY)

- **Regla:** M3-KEY-001 · **Módulo:** M3 · **CWE:** CWE-321
- **Ruta:** `/usr/lib/file/magic.mgc`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

La clave privada va dentro del firmware, así que es la misma en todas las unidades y cualquiera que descargue el firmware la tiene.

**Evidencia:**

```text
-----BEGIN OPENSSH PRIVATE KEY-----
```

**Recomendación:** Eliminar la clave del firmware y generar claves únicas en el primer arranque.

### 1135. [HIGH] Clave privada embebida (OPENSSH PRIVATE KEY)

- **Regla:** M3-KEY-001 · **Módulo:** M3 · **CWE:** CWE-321
- **Ruta:** `/usr/lib/openssh/ssh-keysign`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

La clave privada va dentro del firmware, así que es la misma en todas las unidades y cualquiera que descargue el firmware la tiene. Si es una clave de host SSH, todas las consolas comparten identidad y se puede suplantar a cualquiera de ellas (man-in-the-middle).

**Evidencia:**

```text
-----BEGIN OPENSSH PRIVATE KEY-----
```

**Recomendación:** Eliminar la clave del firmware y generar claves únicas en el primer arranque.

### 1136. [HIGH] Clave privada embebida (RSA PRIVATE KEY)

- **Regla:** M3-KEY-001 · **Módulo:** M3 · **CWE:** CWE-321
- **Ruta:** `/usr/lib/python3/dist-packages/Cryptodome/SelfTest/Cipher/__pycache__/test_pkcs1_15.cpython-310.pyc`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

La clave privada va dentro del firmware, así que es la misma en todas las unidades y cualquiera que descargue el firmware la tiene.

**Evidencia:**

```text
-----BEGIN RSA PRIVATE KEY-----
```

**Recomendación:** Eliminar la clave del firmware y generar claves únicas en el primer arranque.

### 1137. [HIGH] Clave privada embebida (RSA PRIVATE KEY)

- **Regla:** M3-KEY-001 · **Módulo:** M3 · **CWE:** CWE-321
- **Ruta:** `/usr/lib/python3/dist-packages/Cryptodome/SelfTest/Cipher/test_pkcs1_15.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

La clave privada va dentro del firmware, así que es la misma en todas las unidades y cualquiera que descargue el firmware la tiene.

**Evidencia:**

```text
-----BEGIN RSA PRIVATE KEY-----
```

**Recomendación:** Eliminar la clave del firmware y generar claves únicas en el primer arranque.

### 1138. [HIGH] Clave privada embebida (EC PRIVATE KEY)

- **Regla:** M3-KEY-001 · **Módulo:** M3 · **CWE:** CWE-321
- **Ruta:** `/usr/lib/python3/dist-packages/Cryptodome/SelfTest/PublicKey/__pycache__/test_import_ECC.cpython-310.pyc`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

La clave privada va dentro del firmware, así que es la misma en todas las unidades y cualquiera que descargue el firmware la tiene.

**Evidencia:**

```text
-----BEGIN EC PRIVATE KEY-----
```

**Recomendación:** Eliminar la clave del firmware y generar claves únicas en el primer arranque.

### 1139. [HIGH] Clave privada embebida (EC PRIVATE KEY)

- **Regla:** M3-KEY-001 · **Módulo:** M3 · **CWE:** CWE-321
- **Ruta:** `/usr/lib/python3/dist-packages/Cryptodome/SelfTest/PublicKey/test_import_ECC.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

La clave privada va dentro del firmware, así que es la misma en todas las unidades y cualquiera que descargue el firmware la tiene.

**Evidencia:**

```text
-----BEGIN EC PRIVATE KEY-----
```

**Recomendación:** Eliminar la clave del firmware y generar claves únicas en el primer arranque.

### 1140. [HIGH] Clave privada embebida (RSA PRIVATE KEY)

- **Regla:** M3-KEY-001 · **Módulo:** M3 · **CWE:** CWE-321
- **Ruta:** `/usr/lib/python3/dist-packages/Cryptodome/SelfTest/Signature/__pycache__/test_pkcs1_15.cpython-310.pyc`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

La clave privada va dentro del firmware, así que es la misma en todas las unidades y cualquiera que descargue el firmware la tiene.

**Evidencia:**

```text
-----BEGIN RSA PRIVATE KEY-----
```

**Recomendación:** Eliminar la clave del firmware y generar claves únicas en el primer arranque.

### 1141. [HIGH] Clave privada embebida (RSA PRIVATE KEY)

- **Regla:** M3-KEY-001 · **Módulo:** M3 · **CWE:** CWE-321
- **Ruta:** `/usr/lib/python3/dist-packages/Cryptodome/SelfTest/Signature/__pycache__/test_pss.cpython-310.pyc`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

La clave privada va dentro del firmware, así que es la misma en todas las unidades y cualquiera que descargue el firmware la tiene.

**Evidencia:**

```text
-----BEGIN RSA PRIVATE KEY-----
```

**Recomendación:** Eliminar la clave del firmware y generar claves únicas en el primer arranque.

### 1142. [HIGH] Clave privada embebida (RSA PRIVATE KEY)

- **Regla:** M3-KEY-001 · **Módulo:** M3 · **CWE:** CWE-321
- **Ruta:** `/usr/lib/python3/dist-packages/Cryptodome/SelfTest/Signature/test_pkcs1_15.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

La clave privada va dentro del firmware, así que es la misma en todas las unidades y cualquiera que descargue el firmware la tiene.

**Evidencia:**

```text
-----BEGIN RSA PRIVATE KEY-----
```

**Recomendación:** Eliminar la clave del firmware y generar claves únicas en el primer arranque.

### 1143. [HIGH] Clave privada embebida (RSA PRIVATE KEY)

- **Regla:** M3-KEY-001 · **Módulo:** M3 · **CWE:** CWE-321
- **Ruta:** `/usr/lib/python3/dist-packages/Cryptodome/SelfTest/Signature/test_pss.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

La clave privada va dentro del firmware, así que es la misma en todas las unidades y cualquiera que descargue el firmware la tiene.

**Evidencia:**

```text
-----BEGIN RSA PRIVATE KEY-----
```

**Recomendación:** Eliminar la clave del firmware y generar claves únicas en el primer arranque.

### 1144. [HIGH] Clave privada embebida (OPENSSH PRIVATE KEY)

- **Regla:** M3-KEY-001 · **Módulo:** M3 · **CWE:** CWE-321
- **Ruta:** `/usr/lib/python3/dist-packages/cryptography/hazmat/primitives/serialization/__pycache__/ssh.cpython-310.pyc`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

La clave privada va dentro del firmware, así que es la misma en todas las unidades y cualquiera que descargue el firmware la tiene. Si es una clave de host SSH, todas las consolas comparten identidad y se puede suplantar a cualquiera de ellas (man-in-the-middle).

**Evidencia:**

```text
-----BEGIN OPENSSH PRIVATE KEY-----
```

**Recomendación:** Eliminar la clave del firmware y generar claves únicas en el primer arranque.

### 1145. [HIGH] Clave privada embebida (OPENSSH PRIVATE KEY)

- **Regla:** M3-KEY-001 · **Módulo:** M3 · **CWE:** CWE-321
- **Ruta:** `/usr/lib/python3/dist-packages/cryptography/hazmat/primitives/serialization/ssh.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

La clave privada va dentro del firmware, así que es la misma en todas las unidades y cualquiera que descargue el firmware la tiene. Si es una clave de host SSH, todas las consolas comparten identidad y se puede suplantar a cualquiera de ellas (man-in-the-middle).

**Evidencia:**

```text
-----BEGIN OPENSSH PRIVATE KEY-----
```

**Recomendación:** Eliminar la clave del firmware y generar claves únicas en el primer arranque.

### 1146. [HIGH] Clave privada embebida (DSA PRIVATE KEY, ENCRYPTED PRIVATE KEY, PRIVATE KEY, RSA PRIVATE KEY, TSS2 PRIVATE KEY)

- **Regla:** M3-KEY-001 · **Módulo:** M3 · **CWE:** CWE-321
- **Ruta:** `/usr/sbin/NetworkManager`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

La clave privada va dentro del firmware, así que es la misma en todas las unidades y cualquiera que descargue el firmware la tiene.

**Evidencia:**

```text
-----BEGIN DSA PRIVATE KEY----- / -----BEGIN ENCRYPTED PRIVATE KEY----- / -----BEGIN PRIVATE KEY----- / -----BEGIN RSA PRIVATE KEY----- / -----BEGIN TSS2 PRIVATE KEY-----
```

**Recomendación:** Eliminar la clave del firmware y generar claves únicas en el primer arranque.

### 1147. [HIGH] Clave privada embebida (OPENSSH PRIVATE KEY)

- **Regla:** M3-KEY-001 · **Módulo:** M3 · **CWE:** CWE-321
- **Ruta:** `/usr/sbin/sshd`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

La clave privada va dentro del firmware, así que es la misma en todas las unidades y cualquiera que descargue el firmware la tiene. Si es una clave de host SSH, todas las consolas comparten identidad y se puede suplantar a cualquiera de ellas (man-in-the-middle).

**Evidencia:**

```text
-----BEGIN OPENSSH PRIVATE KEY-----
```

**Recomendación:** Eliminar la clave del firmware y generar claves únicas en el primer arranque.

### 1148. [HIGH] Clave privada embebida (TSS2 PRIVATE KEY)

- **Regla:** M3-KEY-001 · **Módulo:** M3 · **CWE:** CWE-321
- **Ruta:** `/usr/sbin/wpa_supplicant`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

La clave privada va dentro del firmware, así que es la misma en todas las unidades y cualquiera que descargue el firmware la tiene.

**Evidencia:**

```text
-----BEGIN TSS2 PRIVATE KEY-----
```

**Recomendación:** Eliminar la clave del firmware y generar claves únicas en el primer arranque.

### 1149. [HIGH] Directorio escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/etc/chatscripts`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. En esta ruta eso permite sustituir binarios, scripts o configuración que ejecuta root.

**Evidencia:**

```text
drwxrwsrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 1150. [HIGH] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/etc/chatscripts/gprs`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. En esta ruta eso permite sustituir binarios, scripts o configuración que ejecuta root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 1151. [HIGH] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/etc/chatscripts/pap`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. En esta ruta eso permite sustituir binarios, scripts o configuración que ejecuta root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 1152. [HIGH] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/etc/chatscripts/provider`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. En esta ruta eso permite sustituir binarios, scripts o configuración que ejecuta root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 1153. [HIGH] Directorio escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/etc/polkit-1/localauthority`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. En esta ruta eso permite sustituir binarios, scripts o configuración que ejecuta root.

**Evidencia:**

```text
drwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 1154. [HIGH] Directorio escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/etc/polkit-1/localauthority/10-vendor.d`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. En esta ruta eso permite sustituir binarios, scripts o configuración que ejecuta root.

**Evidencia:**

```text
drwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 1155. [HIGH] Directorio escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/etc/polkit-1/localauthority/20-org.d`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. En esta ruta eso permite sustituir binarios, scripts o configuración que ejecuta root.

**Evidencia:**

```text
drwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 1156. [HIGH] Directorio escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/etc/polkit-1/localauthority/30-site.d`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. En esta ruta eso permite sustituir binarios, scripts o configuración que ejecuta root.

**Evidencia:**

```text
drwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 1157. [HIGH] Directorio escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/etc/polkit-1/localauthority/50-local.d`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. En esta ruta eso permite sustituir binarios, scripts o configuración que ejecuta root.

**Evidencia:**

```text
drwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 1158. [HIGH] Directorio escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/etc/polkit-1/localauthority/90-mandatory.d`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. En esta ruta eso permite sustituir binarios, scripts o configuración que ejecuta root.

**Evidencia:**

```text
drwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 1159. [HIGH] Directorio escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/etc/ppp/peers`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. En esta ruta eso permite sustituir binarios, scripts o configuración que ejecuta root.

**Evidencia:**

```text
drwxrwsrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 1160. [HIGH] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/etc/ppp/peers/provider`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. En esta ruta eso permite sustituir binarios, scripts o configuración que ejecuta root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 1161. [HIGH] Directorio escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/etc/ssl/private`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. En esta ruta eso permite sustituir binarios, scripts o configuración que ejecuta root.

**Evidencia:**

```text
drwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 1162. [HIGH] Directorio escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/root`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. En esta ruta eso permite sustituir binarios, scripts o configuración que ejecuta root.

**Evidencia:**

```text
drwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 1163. [HIGH] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/root/.bash_history`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. En esta ruta eso permite sustituir binarios, scripts o configuración que ejecuta root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 1164. [HIGH] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/root/.bashrc`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo. En esta ruta eso permite sustituir binarios, scripts o configuración que ejecuta root.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 1165. [MEDIUM] Clave privada embebida (ENCRYPTED PRIVATE KEY)

- **Regla:** M3-KEY-001 · **Módulo:** M3 · **CWE:** CWE-321
- **Ruta:** `/usr/lib/aarch64-linux-gnu/libgio-2.0.a`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

La clave privada va dentro del firmware, así que es la misma en todas las unidades y cualquiera que descargue el firmware la tiene. La clave está cifrada; el riesgo depende de la robustez de la contraseña.

**Evidencia:**

```text
-----BEGIN ENCRYPTED PRIVATE KEY-----
```

**Recomendación:** Eliminar la clave del firmware y generar claves únicas en el primer arranque.

### 1166. [MEDIUM] Clave privada embebida (ENCRYPTED PRIVATE KEY)

- **Regla:** M3-KEY-001 · **Módulo:** M3 · **CWE:** CWE-321
- **Ruta:** `/usr/lib/aarch64-linux-gnu/libgio-2.0.so.0.7200.4`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

La clave privada va dentro del firmware, así que es la misma en todas las unidades y cualquiera que descargue el firmware la tiene. La clave está cifrada; el riesgo depende de la robustez de la contraseña.

**Evidencia:**

```text
-----BEGIN ENCRYPTED PRIVATE KEY-----
```

**Recomendación:** Eliminar la clave del firmware y generar claves únicas en el primer arranque.

### 1167. [MEDIUM] Clave privada embebida (DSA PRIVATE KEY, EC PRIVATE KEY, OPENSSH PRIVATE KEY, RSA PRIVATE KEY)

- **Regla:** M3-KEY-001 · **Módulo:** M3 · **CWE:** CWE-321
- **Ruta:** `/usr/lib/aarch64-linux-gnu/libssh-gcrypt.so.4.8.7`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

La clave privada va dentro del firmware, así que es la misma en todas las unidades y cualquiera que descargue el firmware la tiene. Si es una clave de host SSH, todas las consolas comparten identidad y se puede suplantar a cualquiera de ellas (man-in-the-middle). La clave está cifrada; el riesgo depende de la robustez de la contraseña.

**Evidencia:**

```text
-----BEGIN DSA PRIVATE KEY----- / -----BEGIN EC PRIVATE KEY----- / -----BEGIN OPENSSH PRIVATE KEY----- / -----BEGIN RSA PRIVATE KEY-----
```

**Recomendación:** Eliminar la clave del firmware y generar claves únicas en el primer arranque.

### 1168. [MEDIUM] Clave privada embebida (ENCRYPTED PRIVATE KEY)

- **Regla:** M3-KEY-001 · **Módulo:** M3 · **CWE:** CWE-321
- **Ruta:** `/usr/lib/arm-linux-gnueabihf/libgio-2.0.a`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

La clave privada va dentro del firmware, así que es la misma en todas las unidades y cualquiera que descargue el firmware la tiene. La clave está cifrada; el riesgo depende de la robustez de la contraseña.

**Evidencia:**

```text
-----BEGIN ENCRYPTED PRIVATE KEY-----
```

**Recomendación:** Eliminar la clave del firmware y generar claves únicas en el primer arranque.

### 1169. [MEDIUM] Clave privada embebida (ENCRYPTED PRIVATE KEY)

- **Regla:** M3-KEY-001 · **Módulo:** M3 · **CWE:** CWE-321
- **Ruta:** `/usr/lib/arm-linux-gnueabihf/libgio-2.0.so.0.7200.4`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

La clave privada va dentro del firmware, así que es la misma en todas las unidades y cualquiera que descargue el firmware la tiene. La clave está cifrada; el riesgo depende de la robustez de la contraseña.

**Evidencia:**

```text
-----BEGIN ENCRYPTED PRIVATE KEY-----
```

**Recomendación:** Eliminar la clave del firmware y generar claves únicas en el primer arranque.

### 1170. [MEDIUM] Clave privada embebida (DSA PRIVATE KEY, ENCRYPTED PRIVATE KEY, PRIVATE KEY)

- **Regla:** M3-KEY-001 · **Módulo:** M3 · **CWE:** CWE-321
- **Ruta:** `/usr/lib/python3/dist-packages/Cryptodome/SelfTest/PublicKey/__pycache__/test_import_DSA.cpython-310.pyc`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

La clave privada va dentro del firmware, así que es la misma en todas las unidades y cualquiera que descargue el firmware la tiene. La clave está cifrada; el riesgo depende de la robustez de la contraseña.

**Evidencia:**

```text
-----BEGIN DSA PRIVATE KEY----- / -----BEGIN ENCRYPTED PRIVATE KEY----- / -----BEGIN PRIVATE KEY-----
```

**Recomendación:** Eliminar la clave del firmware y generar claves únicas en el primer arranque.

### 1171. [MEDIUM] Clave privada embebida (ENCRYPTED PRIVATE KEY, PRIVATE KEY, RSA PRIVATE KEY)

- **Regla:** M3-KEY-001 · **Módulo:** M3 · **CWE:** CWE-321
- **Ruta:** `/usr/lib/python3/dist-packages/Cryptodome/SelfTest/PublicKey/__pycache__/test_import_RSA.cpython-310.pyc`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

La clave privada va dentro del firmware, así que es la misma en todas las unidades y cualquiera que descargue el firmware la tiene. La clave está cifrada; el riesgo depende de la robustez de la contraseña.

**Evidencia:**

```text
-----BEGIN ENCRYPTED PRIVATE KEY----- / -----BEGIN PRIVATE KEY----- / -----BEGIN RSA PRIVATE KEY-----
```

**Recomendación:** Eliminar la clave del firmware y generar claves únicas en el primer arranque.

### 1172. [MEDIUM] Clave privada embebida (DSA PRIVATE KEY, ENCRYPTED PRIVATE KEY, PRIVATE KEY)

- **Regla:** M3-KEY-001 · **Módulo:** M3 · **CWE:** CWE-321
- **Ruta:** `/usr/lib/python3/dist-packages/Cryptodome/SelfTest/PublicKey/test_import_DSA.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

La clave privada va dentro del firmware, así que es la misma en todas las unidades y cualquiera que descargue el firmware la tiene. La clave está cifrada; el riesgo depende de la robustez de la contraseña.

**Evidencia:**

```text
-----BEGIN DSA PRIVATE KEY----- / -----BEGIN ENCRYPTED PRIVATE KEY----- / -----BEGIN PRIVATE KEY-----
```

**Recomendación:** Eliminar la clave del firmware y generar claves únicas en el primer arranque.

### 1173. [MEDIUM] Clave privada embebida (ENCRYPTED PRIVATE KEY, PRIVATE KEY, RSA PRIVATE KEY)

- **Regla:** M3-KEY-001 · **Módulo:** M3 · **CWE:** CWE-321
- **Ruta:** `/usr/lib/python3/dist-packages/Cryptodome/SelfTest/PublicKey/test_import_RSA.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

La clave privada va dentro del firmware, así que es la misma en todas las unidades y cualquiera que descargue el firmware la tiene. La clave está cifrada; el riesgo depende de la robustez de la contraseña.

**Evidencia:**

```text
-----BEGIN ENCRYPTED PRIVATE KEY----- / -----BEGIN PRIVATE KEY----- / -----BEGIN RSA PRIVATE KEY-----
```

**Recomendación:** Eliminar la clave del firmware y generar claves únicas en el primer arranque.

### 1174. [MEDIUM] Binario setuid: ssh-keysign

- **Regla:** M3-PERM-001 · **Módulo:** M3 · **CWE:** CWE-250
- **Ruta:** `/usr/lib/openssh/ssh-keysign`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

ssh-keysign se ejecuta con los privilegios de su propietario (setuid).

**Evidencia:**

```text
-rwsr-xr-x uid=0 gid=0
```

**Recomendación:** Quitar el bit (chmod u-s / g-s) salvo que sea imprescindible; en BusyBox, usar FEATURE_SUID con busybox.conf o binarios separados.

### 1175. [MEDIUM] Binario setuid: snap-confine

- **Regla:** M3-PERM-001 · **Módulo:** M3 · **CWE:** CWE-250
- **Ruta:** `/usr/lib/snapd/snap-confine`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

snap-confine se ejecuta con los privilegios de su propietario (setuid).

**Evidencia:**

```text
-rwsr-xr-x uid=0 gid=0
```

**Recomendación:** Quitar el bit (chmod u-s / g-s) salvo que sea imprescindible; en BusyBox, usar FEATURE_SUID con busybox.conf o binarios separados.

### 1176. [MEDIUM] Directorio escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/emuelec`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
drwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 1177. [MEDIUM] Directorio escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/emuelec/configs`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
drwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 1178. [MEDIUM] Directorio escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/emuelec/configs/gptokeyb`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
drwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 1179. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/emuelec/configs/gptokeyb/default.gptk`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 1180. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/emuelec/configs/gptokeyb/solarus-run.gptk`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 1181. [MEDIUM] Directorio escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/emuelec/saturn`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
drwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 1182. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/emuelec/saturn/input.cfg`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=65534 gid=65534
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 1183. [MEDIUM] Directorio escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
drwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 1184. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/ctrl/RA_launch.sh`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 1185. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/ctrl/apps`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 1186. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/ctrl/autocore.sh`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 1187. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/ctrl/autostart`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=1000 gid=1000
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 1188. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/ctrl/bezels.sh`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 1189. [MEDIUM] Directorio escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/ctrl/configs`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
drwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 1190. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/ctrl/joy`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 1191. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/ctrl/joyguid`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 1192. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/ctrl/lastgame`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 1193. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/ctrl/load`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 1194. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/ctrl/ndscheat`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 1195. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/ctrl/printstr`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 1196. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/ctrl/pwr_new.sh`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 1197. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/ctrl/random.sh`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 1198. [MEDIUM] Directorio escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/ctrl/res`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
drwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 1199. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/ctrl/shaders.sh`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 1200. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/ctrl/spy`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 1201. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/ctrl/sw`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 1202. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/ctrl/tips`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 1203. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/ctrl/unzip`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 1204. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/ctrl/volumeCtrl.dge`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 1205. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/ctrl/zip`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 1206. [MEDIUM] Directorio escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
drwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 1207. [MEDIUM] Directorio escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/__pycache__`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
drwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 1208. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/__pycache__/graphic.cpython-310.pyc`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 1209. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/__pycache__/input.cpython-310.pyc`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 1210. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/__pycache__/language.cpython-310.pyc`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 1211. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/__pycache__/main.cpython-310.pyc`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 1212. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/__pycache__/update.cpython-310.pyc`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 1213. [MEDIUM] Directorio escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/data`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
drwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 1214. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/data/35.dep`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 1215. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/data/Roms.dep`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 1216. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/data/apps.dep`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 1217. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/data/hdmi.dep`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 1218. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/data/mnt.dep`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 1219. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/data/psp.dep`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 1220. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/data/shader.dep`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 1221. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/data/usr.dep`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 1222. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/graphic.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 1223. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/input.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 1224. [MEDIUM] Directorio escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/lang`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
drwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 1225. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/lang/de_DE.json`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 1226. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/lang/en_US.json`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 1227. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/lang/es_LA.json`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 1228. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/lang/fr_FR.json`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 1229. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/lang/ja_JP.json`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 1230. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/lang/ko_KR.json`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 1231. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/lang/pt_BR.json`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 1232. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/lang/ru_RU.json`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 1233. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/lang/zh_CN.json`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 1234. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/lang/zh_TW.json`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 1235. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/language.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 1236. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/main.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 1237. [MEDIUM] Directorio escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/res`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
drwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 1238. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/res/0`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 1239. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/res/1`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 1240. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/res/1.png`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 1241. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/res/2`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 1242. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/res/2.png`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 1243. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/res/3`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 1244. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/res/4`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 1245. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/res/5`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 1246. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/res/6`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 1247. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/res/7`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 1248. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/res/8`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 1249. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/res/9`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 1250. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/res/bootlogo.bmp`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 1251. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/res/bootlogo_28.bmp`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 1252. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/res/error.wav`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 1253. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/res/install.png`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 1254. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/res/sound.wav`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 1255. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/res/unzip`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 1256. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/sdl2.zip`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 1257. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/mod/update.py`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 1258. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/update.log`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 1259. [MEDIUM] Fichero escribible por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/mnt/mod/update/update.sh`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Cualquier usuario o proceso puede modificarlo.

**Evidencia:**

```text
-rwxrwxrwx uid=0 gid=0
```

**Recomendación:** Quitar el permiso de escritura para otros (chmod o-w).

### 1260. [MEDIUM] Servicio remoto en el arranque: sshd

- **Regla:** M3-SVC-001 · **Módulo:** M3 · **CWE:** CWE-1188, CWE-319
- **Ruta:** `/etc/init.d/ssh`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

Servidor SSH expuesto: el riesgo depende de las credenciales y claves de host.

**Evidencia:**

```text
línea 16: test -x /usr/sbin/sshd || exit 0
```

**Recomendación:** Desactivar el servicio por defecto o dejar que el usuario lo active, con credenciales propias de cada dispositivo.

### 1261. [LOW] Clave privada embebida (PRIVATE KEY)

- **Regla:** M3-KEY-001 · **Módulo:** M3 · **CWE:** CWE-321
- **Ruta:** `/usr/share/doc/libio-socket-ssl-perl/examples/simulate_proxy.pl`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

La clave privada va dentro del firmware, así que es la misma en todas las unidades y cualquiera que descargue el firmware la tiene. La ruta sugiere que es una clave de ejemplo o de tests.

**Evidencia:**

```text
-----BEGIN PRIVATE KEY-----
```

**Recomendación:** Eliminar la clave del firmware y generar claves únicas en el primer arranque.

### 1262. [LOW] Clave privada embebida (RSA PRIVATE KEY)

- **Regla:** M3-KEY-001 · **Módulo:** M3 · **CWE:** CWE-321
- **Ruta:** `/usr/share/doc/libnet-ssleay-perl/examples/server_key.pem`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

La clave privada va dentro del firmware, así que es la misma en todas las unidades y cualquiera que descargue el firmware la tiene. La clave está cifrada; el riesgo depende de la robustez de la contraseña. La ruta sugiere que es una clave de ejemplo o de tests.

**Evidencia:**

```text
-----BEGIN RSA PRIVATE KEY-----
```

**Recomendación:** Eliminar la clave del firmware y generar claves únicas en el primer arranque.

### 1263. [LOW] Binario setuid: fusermount3

- **Regla:** M3-PERM-001 · **Módulo:** M3 · **CWE:** CWE-250
- **Ruta:** `/usr/bin/fusermount3`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

fusermount3 se ejecuta con los privilegios de su propietario (setuid).

**Evidencia:**

```text
-rwsr-xr-x uid=0 gid=0
```

**Recomendación:** Quitar el bit (chmod u-s / g-s) salvo que sea imprescindible; en BusyBox, usar FEATURE_SUID con busybox.conf o binarios separados.

### 1264. [LOW] Binario setgid: ssh-agent

- **Regla:** M3-PERM-001 · **Módulo:** M3 · **CWE:** CWE-250
- **Ruta:** `/usr/bin/ssh-agent`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

ssh-agent se ejecuta con los privilegios de su propietario (setgid).

**Evidencia:**

```text
-rwxr-sr-x uid=0 gid=112
```

**Recomendación:** Quitar el bit (chmod u-s / g-s) salvo que sea imprescindible; en BusyBox, usar FEATURE_SUID con busybox.conf o binarios separados.

### 1265. [LOW] Binario setgid: write.ul

- **Regla:** M3-PERM-001 · **Módulo:** M3 · **CWE:** CWE-250
- **Ruta:** `/usr/bin/write.ul`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

write.ul se ejecuta con los privilegios de su propietario (setgid).

**Evidencia:**

```text
-rwxr-sr-x uid=0 gid=0
```

**Recomendación:** Quitar el bit (chmod u-s / g-s) salvo que sea imprescindible; en BusyBox, usar FEATURE_SUID con busybox.conf o binarios separados.

### 1266. [INFO] Más rutas escribibles por todos

- **Regla:** M3-PERM-002 · **Módulo:** M3 · **CWE:** CWE-732
- **Ruta:** `/`
- **Rootfs:** `/home/ivan/firmscope-salidas/2026-11-24-1715-rg35xx-plus-stock/extracted/p5-rootfs`

**Evidencia:**

```text
179 rutas más no se muestran (límite 100); ver metadata-N.json
```
