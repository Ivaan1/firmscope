# FirmScope

[![tests](https://github.com/Ivaan1/firmscope/actions/workflows/tests.yml/badge.svg)](https://github.com/Ivaan1/firmscope/actions/workflows/tests.yml)
![Python](https://img.shields.io/badge/python-3.10%2B-blue)
[![Licencia: MIT](https://img.shields.io/badge/licencia-MIT-green)](LICENSE)

**Análisis de seguridad del firmware de consolas portátiles clon** (Anbernic, Miyoo…).
FirmScope recibe una imagen de firmware o el volcado completo de una microSD, extrae el
sistema Linux que lleva dentro **sin ejecutar nada de él**, le pasa 8 reglas de análisis
estático asociadas a debilidades CWE y, si se le pide, un triaje con IA. El resultado es un
informe en JSON, Markdown y un dashboard HTML, con cada hallazgo trazado: regla, CWE,
severidad, ruta dentro del firmware y evidencia.

> **In English.** FirmScope is a static security analyzer for the firmware of cheap handheld
> game consoles. It extracts the embedded Linux root filesystem from a firmware image or a
> raw microSD dump without executing anything, runs 8 CWE-mapped rules (hard-coded
> credentials, exposed services, unsafe permissions, embedded private keys, insecure
> updates) and can optionally ask an LLM to triage the findings. Validated on a real 16 GB
> factory dump and in a blind evaluation where another AI seeded the vulnerabilities.
> Documentation is in Spanish.

## Lo más destacado

- **Probado sobre hardware real.** Sobre un volcado de 16 GB de la microSD de fábrica de una
  Anbernic RG35XX Plus da 230 hallazgos, con un **97 % de precisión** revisados a mano: claves
  privadas SSH de fábrica dentro de la imagen, un actualizador que instala paquetes sin
  verificar firma y ficheros de root escribibles por cualquiera.
- **Un fallo crítico en un firmware oficial.** En el firmware 0628 de la Miyoo Mini Plus el
  arranque lanza `telnetd -l sh`: una shell de root sin contraseña para cualquiera en la
  misma red WiFi.
- **Evaluación ciega.** Otra IA (Codex), sin ver el código, sembró vulnerabilidades y
  señuelos en un firmware real. FirmScope detectó **5 de 10** (las 2 críticas incluidas) y
  **0 de 3 señuelos** dieron falso positivo. La prueba destapó además un fallo de la propia
  herramienta, ya corregido. [Detalles](docs/evidencias/evaluacion-ciega/README.md)
- **IA con salvaguardas.** El triaje con IA es opcional: enmascara secretos antes de enviar
  nada, trata el contenido del firmware como dato no confiable (prompt injection), valida la
  respuesta y nunca cambia una severidad.
- **141 tests**, dashboard HTML autocontenido con CSP, imagen Docker sin red ni privilegios y
  una carpeta de [evidencias](docs/evidencias/README.md) con cada ejecución real.

![Dashboard de FirmScope sobre el volcado de la RG35XX Plus](docs/img/dashboard.png)

## Uso rápido

```bash
# Linux o WSL (Ubuntu 24.04)
bash scripts/instalar-dependencias-wsl.sh        # binwalk v3, e2fsprogs, squashfs-tools
python3 -m venv .venv && source .venv/bin/activate && pip install -e ".[dev]"

firmscope analyze firmware.img --out salida/      # informe en salida/report.html
firmscope analyze firmware.img --out salida/ --ai # con triaje de IA (ver «Triaje con IA»)
```

Sin instalar nada más que Docker: ver [Instalación con Docker](#instalación-con-docker-windows-macos-o-linux-sin-wsl).

> **Aviso.** Proyecto académico (asignatura *Proyectos de Ciberseguridad*, U-TAD, curso
> 2026/27). Solo se han analizado un volcado de un dispositivo propio y firmware oficial
> descargado de la web del fabricante, en un entorno controlado. El repositorio no contiene
> ninguna imagen de firmware. Los hallazgos son resultados de análisis estático sobre la
> imagen y no se han verificado en el dispositivo: indican configuraciones de riesgo, no
> vulnerabilidades explotables confirmadas. Usa la herramienta solo con firmware que tengas
> derecho a analizar. Ver [Aviso legal y divulgación](#aviso-legal-y-divulgación).

## Cómo funciona

```
 imagen / rootfs ──► M1 Ingesta ──► M2 Extracción ──► M3 Reglas ──► [M5 IA] ──► M6 Informe
                     tipo, hashes   │                 8 reglas      opcional    JSON, Markdown,
                                    │                                           dashboard HTML
                                    ├─ volcado de disco (GPT/MBR):
                                    │    tabla de particiones → particiones Linux
                                    │    con debugfs (ext) / unsquashfs (squashfs)
                                    ├─ otro firmware: binwalk v3
                                    └─ metadatos reales (permisos, setuid, dueños,
                                       enlaces) leídos de la imagen con debugfs
                                       o unsquashfs
```

1. **M1 · Ingesta.** Identifica la entrada por sus firmas (GPT, ext4, squashfs, uImage…)
   y calcula MD5 y SHA-256. También acepta un directorio con un rootfs ya extraído.
2. **M2 · Extracción.**
   - Si la imagen es un **volcado de disco** (tabla GPT o MBR), lee la tabla de particiones,
     identifica el sistema de ficheros de cada una por su firma y extrae solo las
     particiones Linux, leyendo directamente de la imagen. No copia particiones ni las
     carga en memoria.
   - Si no lo es, usa **binwalk v3**.
   - Después localiza el rootfs y lee sus **metadatos reales** (permisos, setuid,
     propietarios y destino de los enlaces) de la propia imagen, con `debugfs` (ext) o
     `unsquashfs` (squashfs), porque las herramientas de extracción los pierden.
3. **M3 · Análisis estático.** Ocho reglas registradas sobre el rootfs (ver abajo).
4. **M5 · Triaje con IA (opcional).** Prioriza y explica los hallazgos y busca fallos que las
   reglas no ven (ver abajo).
5. **M6 · Informe.** `report.json` (para máquinas), `report.md` (para personas) y
   `report.html` (dashboard), ordenados por severidad.

## Estado

| Módulo | Función | Estado |
|---|---|---|
| M1 · Ingesta | Tipo de la entrada, MD5 y SHA-256 | ✅ |
| M2 · Extracción | Volcados de disco por particiones (debugfs/unsquashfs) y resto con binwalk v3. Localiza el rootfs y lee sus metadatos de la imagen (debugfs para ext, unsquashfs para squashfs) | ✅ |
| M3 · Análisis estático | 8 reglas con su CWE | ✅ |
| M4 · Análisis OTA | Mecanismo de actualización | 🔁 Integrado en M3 como la regla `M3-OTA-001` |
| M5 · Triaje con IA | Opcional (`--ai`): prioriza y explica los hallazgos y revisa la configuración en busca de fallos semánticos | ✅ |
| M6 · Informe | JSON, Markdown y HTML con dashboard | ✅ |

**Cambios respecto al planteamiento inicial:**
- **M4 pasa a ser una regla de M3.** El análisis del mecanismo de actualización es estático,
  sobre los mismos scripts del rootfs, así que encaja como una regla más. La ingeniería
  inversa del formato OTA queda como trabajo futuro.
- **M2 no usa binwalk con los volcados de disco.** binwalk v3 carga la imagen entera en
  memoria: con el volcado de 16 GB de la RG35XX Plus se quedó sin RAM y aun así terminó con
  código 0, así que el primer informe salió vacío.

## Resultados sobre la RG35XX Plus (volcado de fábrica)

Volcado de la microSD de fábrica de una consola propia (15,6 GB, GPT con 7 particiones). La
evolución completa, con cada ejecución, está en el [índice de evidencias](docs/evidencias/README.md).

| Ejecución | Hallazgos | Qué pasó |
|---|---|---|
| [24/11 15:15](docs/evidencias/rg35xx-plus/2026-11-24-1515-rg35xx-plus-stock/) | 0 | binwalk se quedó sin memoria y salió con código 0: se cambió la extracción a particiones |
| [24/11 17:15](docs/evidencias/rg35xx-plus/2026-11-24-1715-rg35xx-plus-stock/) | 1.266 | Primera ejecución completa: el 89 % eran falsos positivos (código de bibliotecas Python) |
| [26/11 21:35](docs/evidencias/rg35xx-plus/2026-11-26-2135-rg35xx-plus-stock/) | 475 | Con las particiones auxiliares: 250 falsos positivos en ficheros de traducción |
| [27/11 00:44](docs/evidencias/rg35xx-plus/2026-11-27-0044-rg35xx-plus-stock/) | **230** | Ejecución final: 7 falsos positivos (223/230, 97 %) |

Hallazgos más relevantes:
- **Claves privadas de host SSH de fábrica** en `/etc/ssh/`, con `ssh.service` habilitado. Si
  todas las unidades se graban con la misma imagen, comparten identidad SSH.
- **Actualizador del fabricante** que descomprime paquetes en `/` sin verificar ninguna firma,
  pone permisos 777 a scripts del sistema y desinstala las actualizaciones automáticas.
- **Escribibles por todos y propiedad de root:** `/root/.bashrc`, `/etc/ssl/private` y los
  directorios `localauthority` de polkit; y casi toda la partición de aplicaciones del fabricante.
- **Contraseña WiFi del punto de acceso** escrita en `/etc/hostapd/hostapd.conf` (sale
  enmascarada en el informe).

## Reglas de análisis estático (M3)

| Regla | Qué detecta | Severidad | CWE |
|---|---|---|---|
| `M3-CRED-001` | Cuentas sin contraseña, hashes débiles (DES, MD5), hashes en `/etc/passwd` y cuentas extra con UID 0 | Crítica / alta / media | CWE-258, CWE-916 |
| `M3-CRED-002` | Contraseñas, claves WiFi y tokens en claro en scripts y configs (`psk=`, `password=`, `chpasswd`...) | Alta | CWE-798 |
| `M3-SVC-001` | Servicios remotos lanzados en el arranque (telnetd, adbd, adb por TCP, dropbear/sshd, FTP, SMB, HTTP), también como unidades de systemd habilitadas; `telnetd -l sh` (shell sin autenticación) es crítico | Crítica / alta / media | CWE-1188, CWE-319 |
| `M3-SVC-002` | Shell sin contraseña en la consola serie o local (`inittab`, `getty -n -l /bin/sh`, `--autologin root`) | Media | CWE-306 |
| `M3-PERM-001` | Binarios setuid/setgid, con más severidad si dan root directo (busybox, shells, intérpretes; GTFOBins) | Alta / media / baja | CWE-250 |
| `M3-PERM-002` | Ficheros y directorios escribibles por todos fuera de `/tmp`, `/dev`, `/run`...; alta en rutas del sistema y en cualquier script | Alta / media | CWE-732 |
| `M3-KEY-001` | Claves privadas completas (PEM/OpenSSH) y claves de host de dropbear embebidas | Alta / media / baja | CWE-321 |
| `M3-OTA-001` | Actualizaciones: descargas por HTTP, TLS sin verificar e instalación sin verificar la firma | Alta / media | CWE-494, CWE-319, CWE-295 |

Las reglas son heurísticas y estáticas:
- Pueden dar falsos positivos (p. ej. un script de arranque que existe pero no se ejecuta)
  y no ven lo que solo ocurre en ejecución.
- Para reducir el ruido, CRED-002 ignora el código de terceros (bibliotecas, documentación,
  dpkg) y KEY-001 exige una clave completa, no solo el texto de la cabecera.
- Los secretos nunca aparecen completos en el informe: se muestran los dos primeros
  caracteres y la longitud, y de las claves privadas solo la cabecera.

## Métricas: firmware vulnerable de referencia

`scripts/firmware_referencia.py` genera un volcado de disco GPT (como el de una microSD) con
un fallo sembrado por cada regla, incluidos hallazgos críticos, y señuelos que no deben dar
hallazgo (ficheros de traducción, un certificado público, un getty normal). También lleva
una partición `appfs` que se monta desde un script de arranque. Junto a la imagen escribe
`esperado.json`, la lista de lo que la herramienta debe encontrar.

```bash
python3 scripts/firmware_referencia.py salida/referencia
firmscope analyze salida/referencia/referencia.img --out salida/analisis
python3 scripts/medir_deteccion.py salida/analisis/report.json salida/referencia/esperado.json
```

`medir_deteccion.py` calcula la tasa de detección, la precisión, la severidad correcta y los
hallazgos no esperados, regla por regla. Resultado actual: 16 de 16 fallos detectados, sin
hallazgos no esperados y con la severidad correcta en todos. El firmware y las reglas los ha
diseñado el mismo autor: esto mide que no hay regresiones, no la eficacia sobre firmware real.
La eficacia real se mide con la revisión manual de las ejecuciones en `docs/evidencias/` y con
la evaluación ciega. `tests/test_referencia.py` lo comprueba en cada `pytest`.

## Evaluación ciega (fallos sembrados por otra IA)

Para medir la eficacia sin el sesgo del autor, Codex (OpenAI) sembró vulnerabilidades y
señuelos en una copia del rootfs oficial de la Miyoo Mini Plus, sin ver este repositorio. La
clave de respuestas se abrió después de analizar. El procedimiento, los prompts y cada ronda
están en [`docs/evidencias/evaluacion-ciega/`](docs/evidencias/evaluacion-ciega/README.md).

| Ronda | Detección | Señuelos con hallazgo |
|---|---|---|
| 2 · solo reglas (ciega) | 2 de 10 (3 de 10 tras corregir los permisos de squashfs) | 1 de 3 |
| 3 · reglas + IA (ciega, escenario realista) | **5 de 10** (reglas 3, IA 2), las 2 críticas incluidas | **0 de 3** |

Lo que se escapa son sobre todo ficheros de directorios que M5 no revisa (`/appconfigs` y
`/vendor`, propios de la Miyoo).

## Triaje con IA (M5, opcional)

![Sección de triaje con IA del dashboard](docs/img/m5-triaje.png)

Con `--ai`, después de las reglas, un modelo de lenguaje:
- prioriza y explica los hallazgos y marca los posibles falsos positivos, sin cambiar ninguna
  severidad;
- revisa hasta 60 ficheros de configuración y registros y sugiere debilidades que las reglas
  no ven. Las sugerencias van aparte, como "sin verificar".

```bash
cp .env.example .env          # proveedor (gemini, openai o anthropic), modelo y clave de API
git check-ignore .env         # comprueba que no se sube
firmscope analyze imagen.img --out salida --ai
```

Seguridad:
- Desactivado por defecto.
- Los secretos (contraseñas, tokens, hashes, claves privadas) se enmascaran antes de enviar.
- El contenido del firmware va delimitado como dato no confiable.
- La respuesta se valida y se descarta lo que no encaja (rutas no enviadas, campos extra).
- Si el proveedor falla, el informe se genera igual.
- El informe guarda la lista de ficheros enviados.

En Docker no funciona, porque el contenedor va sin red. Sin dependencias nuevas: usa `urllib`.

## Instalación con Docker (Windows, macOS o Linux, sin WSL)

La imagen trae todas las dependencias (binwalk v3 y sus extractores, debugfs, unsquashfs,
Python). Solo hace falta Docker (en Windows, Docker Desktop).

```powershell
git clone https://github.com/Ivaan1/firmscope.git FirmScope
cd FirmScope
docker build -t firmscope .          # unos minutos la primera vez (compila binwalk)

# Analizar (la extracción se borra al terminar; los informes quedan junto a la imagen)
.\scripts\firmscope.ps1 -Imagen D:\firmware\rg35xx_sd.img -Nombre rg35xx-plus-stock

# Analizar y guardar la evidencia en docs\evidencias\
.\scripts\firmscope.ps1 -Imagen D:\firmware\rg35xx_sd.img -Nombre rg35xx-plus-stock `
    -Origen "Volcado de la microSD de fábrica"
```

- **`docker build`** solo hace falta la primera vez y cuando cambian `firmscope/` o el
  `Dockerfile` (p. ej. tras un `git pull`). Las siguientes veces tarda segundos, porque
  reutiliza lo ya compilado.
- **`scripts\firmscope.ps1`** es el comando de cada análisis. `-Nombre` es una etiqueta
  corta para la carpeta de resultados; `-Origen` solo cuando la ejecución deba quedar como
  evidencia; `-Salidas` cambia dónde se guardan los informes (por defecto,
  `firmscope-salidas\` junto a la imagen); `-Conservar` mantiene la extracción.
- PowerShell no ejecuta scripts por defecto. Para permitir los locales, una sola vez:
  `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`. Solo para la ventana actual:
  `Set-ExecutionPolicy -Scope Process Bypass`.

Sin el script, el equivalente es:

```bash
docker run --rm --network none --cap-drop ALL --security-opt no-new-privileges \
  --read-only --tmpfs /tmp \
  -v "<carpeta de la imagen>:/entrada:ro" -v "<carpeta de salida>:/salida" \
  -v firmscope-extraccion:/extraccion \
  firmscope analyze /entrada/<imagen> --out /salida --extract-dir /extraccion
docker volume rm firmscope-extraccion      # borra la extracción (varios GB)
```

La extracción va a un volumen de Docker y no a la carpeta de salida. En Windows, escribir los
miles de ficheros de un rootfs en una carpeta montada es muy lento; dentro del volumen va a la
velocidad del disco. En la carpeta de salida solo quedan los informes.

El contenedor aísla el análisis del firmware, que es entrada no confiable:
- No tiene red.
- No tiene capacidades de root y se ejecuta como un usuario sin privilegios.
- Su sistema de ficheros es de solo lectura.
- La carpeta de la imagen se monta también en solo lectura.

En Windows, Docker Desktop guarda sus datos en un disco virtual que crece. Si C: va justo,
cambia su ubicación en *Settings → Resources → Advanced → Disk image location*.

## Instalación en Linux o WSL (desarrollo)

Requisitos: Linux o WSL (Ubuntu 24.04 recomendado), Python 3.10 o superior.

```bash
git clone https://github.com/Ivaan1/firmscope.git FirmScope
cd FirmScope

# Dependencias externas: binwalk v3 y sus extractores, e2fsprogs (debugfs) y
# squashfs-tools (unsquashfs). Pide la contraseña de sudo.
bash scripts/instalar-dependencias-wsl.sh
# abre una terminal nueva y comprueba:
binwalk --version

# FirmScope en un entorno virtual
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
pytest
```

Sobre las dependencias externas:
- **binwalk** solo hace falta para imágenes que no son volcados de disco (p. ej. ficheros de
  actualización). Tiene que ser la **v3** (en Rust); la v2 en Python tiene otra CLI. Si no
  está en el `PATH`, indica su ruta en `FIRMSCOPE_BINWALK`.
- **Instalar solo binwalk (`cargo install binwalk`) no basta.** Para squashfs, ext4, jffs2,
  UBI o zip llama a programas externos (`sasquatch`, `tsk_recover`, `7z`, `jefferson`...).
  Si falta alguno, termina con código 0 como si todo hubiera ido bien. FirmScope lo detecta
  y avisa.
- **El script de instalación** se basa en `dependencies/ubuntu.sh` del repositorio oficial
  ([ReFirmLabs/binwalk](https://github.com/ReFirmLabs/binwalk)). Verifica el hash del
  paquete de sasquatch e instala jefferson y ubi_reader con pipx.

## Uso

```bash
# Volcado de una microSD o firmware del fabricante
firmscope analyze rg35xx_sd.img --out salida/

# Rootfs ya extraído (un directorio)
firmscope analyze ruta/al/rootfs --out salida/

# Ejecutar y guardar la evidencia en docs/evidencias/ (hash, commit, versiones, salida, informes)
bash scripts/ejecutar-con-evidencias.sh rg35xx_sd.img rg35xx-plus-stock "Volcado de la microSD de fábrica"
```

Copia la imagen al sistema de ficheros de WSL (`~/firmware/`) antes de analizarla: desde
`/mnt/c` todo va mucho más lento.

En `--out` quedan:
- `report.html`: el dashboard (se abre con doble clic, sin servidor).
- `report.json` y `report.md`: el informe.
- `extracted/`: lo extraído (una carpeta por partición en los volcados de disco).
- `metadata-N.json`: inventario de cada rootfs con tipo, permisos, propietario y destino de
  los enlaces de cada fichero.
- `binwalk.json`: el log de binwalk, cuando se usa.

El directorio `extracted/` debe estar vacío o no existir, así que usa un `--out` distinto
para cada análisis.

Códigos de salida:
- `0`: correcto.
- `1`: error de ingesta o extracción.
- `2`: no se encontró ningún rootfs Linux (el informe se genera igualmente).

## Seguridad del propio análisis

El firmware se trata como **entrada no confiable**:

- **Nunca se ejecuta nada del firmware.**
- **Herramientas externas** (binwalk, debugfs, unsquashfs): se lanzan sin shell, con una
  lista de argumentos y con tiempo límite. Ningún nombre de fichero del firmware llega a
  una línea de comandos:
  - debugfs recibe los ficheros por número de inodo.
  - `rdump` se ejecuta dentro del directorio de salida.
  - El nombre de una partición (que viene de la tabla GPT) se limpia antes de usarlo como
    nombre de carpeta.
- **debugfs** abre la imagen en modo solo lectura y no monta nada. Además tiene límites de
  entradas, de profundidad y de enlaces.
- **Enlaces simbólicos:** los recorridos no los siguen, y al resolver rutas se interpretan
  como en un chroot. Ninguna ruta puede salir del rootfs.
- **Lectura:** solo se leen ficheros regulares (no FIFOs ni nodos de dispositivo), con un
  tamaño máximo.
- **Secretos en el informe:** salen siempre enmascarados.
- **Repositorio:** las imágenes, las extracciones y `.env` están en `.gitignore`.

## Tests

```bash
pytest              # 141 tests
pytest -k disk      # solo los de volcados de disco
```

Los tests no necesitan binwalk, firmware real ni conexión (el proveedor de IA se simula):
- Crean rootfs sintéticos en directorios temporales y simulan binwalk.
- Los de volcados de disco montan una imagen GPT sintética, con una partición FAT, una ext4
  con un rootfs y otra vacía. Esos necesitan `mke2fs` y `debugfs` y se saltan si no están
  (p. ej. en Windows sin WSL).
- Los falsos positivos encontrados en la RG35XX Plus tienen su propio test para que no
  vuelvan.

## Estructura

```
firmscope/
  cli.py            Comando `firmscope analyze`: encadena M1 → M2 → M3 → M5 → M6
  ingest.py         M1 · tipo de la entrada y hashes
  disk.py           M2 · tablas de particiones GPT/MBR y extracción por partición
  extract.py        M2 · binwalk, localización del rootfs y lectura segura de ficheros
  metadata.py       M2 · permisos, propietarios y enlaces (debugfs para ext, unsquashfs para squashfs)
  ai.py             M5 · triaje con IA (opcional)
  findings.py       Modelo de hallazgo y severidades
  analyzers/        M3 · registro de reglas y las reglas
    __init__.py       RootfsContext, @register y run_analyzers
    _util.py          utilidades comunes (leer texto, enmascarar secretos...)
    credentials.py    M3-CRED-001, M3-CRED-002
    services.py       M3-SVC-001, M3-SVC-002
    permissions.py    M3-PERM-001, M3-PERM-002
    keys.py           M3-KEY-001
    ota.py            M3-OTA-001
  report.py         M6 · informe JSON y Markdown
  report_html.py    M6 · dashboard HTML
tests/              pytest
scripts/
  instalar-dependencias-wsl.sh   binwalk v3 y extractores
  ejecutar-con-evidencias.sh     ejecución + evidencia en docs/evidencias/
  firmware_referencia.py         firmware vulnerable de referencia
  medir_deteccion.py             métricas contra los fallos esperados
  reempaquetar_squashfs.py       mete un rootfs modificado en una copia de la imagen
docs/evidencias/    Ejecuciones reales (índice en su README.md): ficha, salida, informes y capturas
  evaluacion-ciega/   Evaluación con fallos sembrados por Codex
  revision-externa/   Revisión del proyecto por otra IA
docs/img/           Capturas del README
.github/workflows/  Tests automáticos en cada push
```

## Limitaciones

- Análisis solo estático: no emula el firmware ni observa el tráfico de red.
- Las reglas son heurísticas: un servicio presente no siempre está activo, y quedan falsos
  positivos (7 de 230 en la RG35XX Plus). Ante fallos desconocidos, las reglas solas detectan
  3 de 10 en la evaluación ciega.
- M5 solo revisa 60 ficheros de una lista fija de directorios.
- Las particiones FAT/exFAT no se analizan.
- Las tablas MBR con particiones extendidas o lógicas no se leen.
- Probado con dos fabricantes: Anbernic RG35XX Plus (volcado de fábrica) y Miyoo Mini Plus (firmware oficial 0628).

## Configuración (M5)

Copia `.env.example` a `.env` y rellena los valores en tu máquina. `.env` nunca se sube
al repositorio. Solo se usa con `--ai` (ver "Triaje con IA").

## Aviso legal y divulgación

- FirmScope es una herramienta de análisis estático con fines académicos y defensivos. No
  ejecuta el firmware, no explota nada y no incluye exploits.
- Solo se ha usado con un volcado de un dispositivo propio y con firmware oficial publicado
  por el fabricante. Este repositorio no redistribuye ninguna imagen de firmware: las
  evidencias contienen informes con rutas, metadatos y fragmentos breves, con los secretos
  enmascarados.
- Los hallazgos describen la configuración que trae la imagen analizada en una versión
  concreta. No se han verificado en el dispositivo y pueden estar corregidos en otras
  versiones.
- Si eres fabricante o mantenedor de alguno de estos firmware y quieres comentar un
  hallazgo, abre una *issue* o contacta por GitHub.
- Analiza solo firmware que tengas derecho a analizar.

## Licencia

[MIT](LICENSE) © 2026 Iván Manuel
