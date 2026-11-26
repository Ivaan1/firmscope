# FirmScope

FirmScope analiza la seguridad del firmware de consolas portátiles clon (Anbernic
RG35XX, Miyoo Mini Plus). Recibe una imagen de firmware (un fichero de actualización o el
volcado completo de la microSD), extrae el sistema Linux que lleva dentro, le pasa una
batería de reglas de análisis estático y genera un informe en el que cada hallazgo queda
trazado: regla, CWE, severidad, ruta dentro del firmware y evidencia.

No ejecuta nada del firmware: todo el análisis es estático y en solo lectura.

Proyecto de la asignatura *Proyectos de Ciberseguridad* (U-TAD, curso 2026/27).

## Cómo funciona

```
 imagen / rootfs ──► M1 Ingesta ──► M2 Extracción ──► M3 Reglas ──► M6 Informe
                     tipo, hashes   │                 8 reglas      JSON + Markdown
                                    ├─ volcado de disco (GPT/MBR):
                                    │    tabla de particiones → particiones Linux
                                    │    con debugfs (ext) / unsquashfs (squashfs)
                                    ├─ otro firmware: binwalk v3
                                    └─ metadatos reales (permisos, setuid, dueños,
                                       enlaces) leídos con debugfs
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
     propietarios y destino de los enlaces) con `debugfs`, porque las herramientas de
     extracción los pierden.
3. **M3 · Análisis estático.** Ocho reglas registradas sobre el rootfs (ver abajo).
4. **M6 · Informe.** `report.json` (para máquinas) y `report.md` (para personas),
   ordenados por severidad.

## Estado

| Módulo | Función | Estado |
|---|---|---|
| M1 · Ingesta | Tipo de la entrada, MD5 y SHA-256 | ✅ |
| M2 · Extracción | Volcados de disco por particiones (debugfs/unsquashfs) y resto con binwalk v3. Localiza el rootfs y lee sus metadatos con debugfs | ✅ |
| M3 · Análisis estático | 8 reglas con su CWE | ✅ |
| M4 · Análisis OTA | Mecanismo de actualización | 🔁 Integrado en M3 como la regla `M3-OTA-001` |
| M5 · Triaje con IA | Priorización asistida de hallazgos (opcional) | ⏳ Pendiente |
| M6 · Informe | JSON, Markdown y HTML con dashboard | ✅ |

**Cambios respecto al planteamiento inicial:**
- **M4 pasa a ser una regla de M3.** El análisis del mecanismo de actualización es estático,
  sobre los mismos scripts del rootfs, así que encaja como una regla más. La ingeniería
  inversa del formato OTA queda como trabajo futuro.
- **M2 no usa binwalk con los volcados de disco.** binwalk v3 carga la imagen entera en
  memoria: con el volcado de 16 GB de la RG35XX Plus se quedó sin RAM y aun así terminó con
  código 0, así que el primer informe salió vacío.

## Resultados sobre la RG35XX Plus (firmware de fábrica)

Volcado de la microSD de fábrica (15,6 GB, GPT con 7 particiones). Las evidencias
completas están en [`docs/evidencias/`](docs/evidencias/).

| Ejecución | Hallazgos | Qué pasó |
|---|---|---|
| [15:15](docs/evidencias/2026-11-24-1515-rg35xx-plus-stock/) | 0 | binwalk se quedó sin memoria y salió con código 0. Fallo de la herramienta: se corrigió M2 |
| [17:15](docs/evidencias/2026-11-24-1715-rg35xx-plus-stock/) | 1.266 | Primera ejecución completa. El 89 % eran falsos positivos de CRED-002 (código de bibliotecas Python) |
| [17:32](docs/evidencias/2026-11-24-1732-rg35xx-plus-stock/) | 120 | Tras corregir los falsos positivos. Quedan 2 conocidos |

Hallazgos más relevantes:
- **Claves de host SSH de fábrica** en `/etc/ssh/`, con `ssh.service` habilitado: todas las
  unidades comparten la misma identidad SSH.
- **Contraseña WiFi en claro** del punto de acceso, en `/etc/hostapd/hostapd.conf`.
- **Escribibles por todos y propiedad de root:** `/root/.bashrc`, `/etc/ssl/private`, los
  directorios `localauthority` de polkit y los scripts del fabricante en `/mnt/mod/`
  (incluido su actualizador).

## Reglas de análisis estático (M3)

| Regla | Qué detecta | Severidad | CWE |
|---|---|---|---|
| `M3-CRED-001` | Cuentas sin contraseña, hashes débiles (DES, MD5), hashes en `/etc/passwd` y cuentas extra con UID 0 | Crítica / alta / media | CWE-258, CWE-916 |
| `M3-CRED-002` | Contraseñas, claves WiFi y tokens en claro en scripts y configs (`psk=`, `password=`, `chpasswd`...) | Alta | CWE-798 |
| `M3-SVC-001` | Servicios remotos lanzados en el arranque (telnetd, adbd, adb por TCP, dropbear/sshd, FTP, SMB, HTTP), también como unidades de systemd habilitadas | Alta / media | CWE-1188, CWE-319 |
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
La eficacia real se mide con la revisión manual de las ejecuciones en `docs/evidencias/`.
`tests/test_referencia.py` lo comprueba en cada `pytest`.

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
pytest              # 94 tests
pytest -k disk      # solo los de volcados de disco
```

Los tests no necesitan binwalk ni firmware real:
- Crean rootfs sintéticos en directorios temporales y simulan binwalk.
- Los de volcados de disco montan una imagen GPT sintética, con una partición FAT, una ext4
  con un rootfs y otra vacía. Esos necesitan `mke2fs` y `debugfs` y se saltan si no están
  (p. ej. en Windows sin WSL).
- Los falsos positivos encontrados en la RG35XX Plus tienen su propio test para que no
  vuelvan.

## Estructura

```
firmscope/
  cli.py            Comando `firmscope analyze`: encadena M1 → M2 → M3 → M6
  ingest.py         M1 · tipo de la entrada y hashes
  disk.py           M2 · tablas de particiones GPT/MBR y extracción por partición
  extract.py        M2 · binwalk, localización del rootfs y lectura segura de ficheros
  metadata.py       M2 · permisos, propietarios y enlaces (debugfs para ext)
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
tests/              pytest
scripts/
  instalar-dependencias-wsl.sh   binwalk v3 y extractores
  ejecutar-con-evidencias.sh     ejecución + evidencia en docs/evidencias/
docs/evidencias/    Una carpeta por ejecución real: ficha, salida, informes y capturas
```

## Limitaciones

- Análisis solo estático: no emula el firmware ni observa el tráfico de red.
- Las reglas son heurísticas: un servicio presente no siempre está activo, y quedan falsos
  positivos (2 de 120 en la RG35XX Plus).
- Solo se analizan como rootfs las particiones que contienen un sistema Linux completo.
  Las particiones auxiliares (p. ej. `appfs` en la RG35XX Plus) se extraen pero aún no se
  analizan.
- Las tablas MBR con particiones extendidas o lógicas no se leen.
- Probado con un fabricante (Anbernic, firmware de fábrica de la RG35XX Plus).

## Configuración (M5)

Copia `.env.example` a `.env` y rellena los valores en tu máquina. `.env` nunca se sube
al repositorio.
