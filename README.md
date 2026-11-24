# FirmScope

FirmScope es una herramienta en Python para analizar la seguridad del firmware de
consolas portátiles clon (Anbernic RG35XX, Miyoo Mini Plus). Recibe una imagen de
firmware, la desempaqueta con binwalk v3, ejecuta comprobaciones estáticas sobre el
rootfs Linux y genera un informe en el que cada hallazgo queda trazado: regla, módulo,
severidad, ruta y evidencia.

Proyecto de la asignatura *Proyectos de Ciberseguridad* (U-TAD, curso 2026/27).

## Módulos

| Módulo | Función | Estado |
|---|---|---|
| M1 · Ingesta | Acepta una imagen o un rootfs ya extraído; tipo de fichero, MD5 y SHA-256 | ✅ Base implementada |
| M2 · Extracción | Volcados de disco: tabla de particiones + debugfs/unsquashfs. Resto: binwalk v3. Localiza el/los rootfs Linux | ✅ Implementado |
| M3 · Análisis estático | 8 reglas sobre el rootfs (ver abajo) | ✅ Implementado |
| M4 · Análisis OTA | Mecanismo de actualización del firmware | 🔁 Integrado en M3 como la regla `M3-OTA-001` |
| M5 · Triaje con IA | Priorización asistida de hallazgos (opcional) | ⏳ Pendiente |
| M6 · Informe | JSON y Markdown ordenados por severidad | ✅ JSON + Markdown · HTML y dashboard en la entrega final |

## Reglas de análisis estático (M3)

| Regla | Qué detecta | Severidad | CWE |
|---|---|---|---|
| `M3-CRED-001` | Cuentas sin contraseña, hashes débiles (DES, MD5), hashes en `/etc/passwd` y cuentas extra con UID 0 | Crítica / alta / media | CWE-258, CWE-916 |
| `M3-CRED-002` | Contraseñas, claves WiFi y tokens en claro en scripts y configs (`psk=`, `password=`, `chpasswd`...) | Alta | CWE-798 |
| `M3-SVC-001` | Servicios remotos lanzados en el arranque (telnetd, adbd, adb por TCP, dropbear/sshd, FTP, SMB, HTTP) | Alta / media | CWE-1188, CWE-319 |
| `M3-SVC-002` | Shell sin contraseña en la consola serie o local (`inittab`, `getty -n -l /bin/sh`, `--autologin root`) | Media | CWE-306 |
| `M3-PERM-001` | Binarios setuid/setgid, con más severidad si dan root directo (busybox, shells, intérpretes; GTFOBins) | Alta / media / baja | CWE-250 |
| `M3-PERM-002` | Ficheros y directorios escribibles por todos fuera de `/tmp`, `/dev`, `/run`... | Alta / media | CWE-732 |
| `M3-KEY-001` | Claves privadas PEM/OpenSSH y claves de host de dropbear embebidas | Alta / media / baja | CWE-321 |
| `M3-OTA-001` | Actualizaciones: descargas por HTTP, TLS sin verificar e instalación sin verificar la firma | Alta / media | CWE-494, CWE-319, CWE-295 |

Cada regla indica las debilidades [CWE](https://cwe.mitre.org/) que cubre, y el CWE aparece en
cada hallazgo del informe. Las reglas son heurísticas y estáticas: pueden dar falsos positivos (p. ej. un script de
arranque que existe pero no se ejecuta) y no ven lo que solo ocurre en ejecución. Los
secretos nunca aparecen completos en el informe: se muestran los dos primeros caracteres
y la longitud, y de las claves privadas solo la cabecera.

## Requisitos

- Python 3.10 o superior.
- **binwalk v3** (la versión en Rust). La v2 en Python tiene otra CLI y no es compatible.
  Solo hace falta para analizar imágenes; con un rootfs ya extraído no se usa.

### Instalar binwalk v3

binwalk v3 funciona mejor en Linux. En Windows se recomienda usar WSL (Ubuntu 24.04).

Instalar solo binwalk (`cargo install binwalk`) no basta. binwalk extrae por sí mismo
unos pocos formatos (gzip, xz, MBR...), y para squashfs, ext4, FAT, jffs2, UBI o zip llama
a programas externos (`sasquatch`, `tsk_recover`, `7z`, `jefferson`...). Si falta alguno,
binwalk lo apunta en su log y termina con código 0 como si todo hubiera ido bien.
FirmScope lo detecta y avisa de qué herramienta falta.

El script del repo instala binwalk y todos sus extractores (pide la contraseña de sudo):

```bash
bash scripts/instalar-dependencias-wsl.sh
```

Está basado en `dependencies/ubuntu.sh` del repositorio oficial
([ReFirmLabs/binwalk](https://github.com/ReFirmLabs/binwalk)). Verifica el hash del
paquete de sasquatch e instala jefferson y ubi_reader con pipx en lugar de usar
`pip --break-system-packages`. Al terminar, abre una terminal nueva y comprueba:

```bash
binwalk --version
```

Si binwalk no está en el `PATH`, indica su ruta en la variable `FIRMSCOPE_BINWALK`.

### Volcados de microSD o eMMC (imágenes de disco)

binwalk v3 carga la imagen entera en memoria: con el volcado de una microSD de 16 GB se
queda sin RAM y, aun así, termina con código 0. Por eso, si la imagen tiene una tabla de
particiones (GPT o MBR), FirmScope no usa binwalk:

1. Lee la tabla de particiones sin montar nada.
2. Identifica el sistema de ficheros de cada partición por su firma. Los fabricantes
   suelen marcarlas todas como "Microsoft basic data", así que el tipo no sirve.
3. Extrae solo las particiones Linux, leyendo directamente de la imagen con un
   desplazamiento: ext2/3/4 con `debugfs rdump` y squashfs con `unsquashfs -o`. No se
   copia la partición ni se carga en memoria. Las FAT/exFAT (arranque, juegos) se omiten
   y quedan anotadas en el informe.

Los metadatos (permisos, setuid, propietarios y enlaces) se leen con debugfs de la misma
partición. Si binwalk informa de que se ha quedado sin memoria con otro tipo de imagen,
FirmScope lo trata como un error en lugar de dar un informe vacío.

### Permisos, propietarios y enlaces en particiones ext4

Para ext4 binwalk usa `tsk_recover`, que recupera el contenido de los ficheros pero
convierte los enlaces simbólicos en ficheros normales, pierde permisos y propietario y
no crea los directorios vacíos. Un binario setuid, por ejemplo, queda en disco como un
fichero normal con permisos `644`.

Por eso FirmScope no se fía del disco en ese caso: localiza la imagen ext de la que salió
el rootfs y lee sus metadatos con `debugfs` (paquete e2fsprogs, que Ubuntu trae de
serie). debugfs abre la imagen en solo lectura, no monta nada y no necesita root. Así se
recuperan el modo completo (setuid, setgid, sticky), el uid y el gid y el destino de cada
enlace. Si no hay debugfs, FirmScope usa lo que hay en disco y lo avisa en el informe.

Con squashfs los permisos y los enlaces sí se conservan al extraer, pero los propietarios
no: sin root, todos los ficheros quedan a nombre de quien ejecuta el análisis. En ese caso
el informe indica que los propietarios son desconocidos.

## Instalación

```bash
git clone <url-del-repo> FirmScope
cd FirmScope
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -e ".[dev]"
```

## Uso

```bash
# Imagen de firmware: M1 -> M2 (binwalk) -> M3 -> M6
firmscope analyze firmware.img --out salida/

# Rootfs ya extraído: M1 -> localización de rootfs -> M3 -> M6
firmscope analyze ruta/al/rootfs --out salida/
```

En `--out` quedan:

- `report.json` y `report.md`: el informe.
- `extracted/`: lo que extrajo binwalk (solo con imágenes).
- `binwalk.json`: el log de binwalk, para trazabilidad.
- `metadata-N.json`: inventario de cada rootfs con tipo, permisos, propietario y destino
  de los enlaces de cada fichero.

El directorio `extracted/` debe estar vacío o no existir; usa un `--out` distinto para
cada análisis. Códigos de salida: `0` correcto, `1` error de ingesta o extracción,
`2` no se encontró ningún rootfs Linux (el informe se genera igualmente).

## Seguridad del propio análisis

El firmware se trata como entrada no confiable:

- binwalk se ejecuta sin shell, con lista de argumentos y con tiempo límite.
- Nunca se ejecuta nada del firmware.
- Los recorridos no siguen enlaces simbólicos. Al resolver rutas dentro del rootfs, los
  enlaces se interpretan como en un chroot: ninguna ruta puede salir del rootfs.
- Solo se leen ficheros regulares (no FIFOs ni nodos de dispositivo).
- debugfs se ejecuta en solo lectura, con tiempo límite y con límites de entradas y
  profundidad. Los comandos se le dan por número de inodo, de modo que ningún nombre de
  fichero del firmware llega a su línea de comandos.
- Las imágenes de firmware y los directorios de extracción están en `.gitignore`.

## Tests

```bash
pytest
```

Los tests crean un rootfs sintético en un directorio temporal; no necesitan binwalk ni
firmware real (binwalk se simula). Los tests de enlaces simbólicos se saltan en Windows
si el usuario no tiene permiso para crear enlaces (modo desarrollador desactivado); en
Linux/WSL se ejecutan todos.

## Configuración (M5)

Copia `.env.example` a `.env` y rellena los valores en tu máquina. `.env` nunca se sube
al repositorio.

## Estructura

```
firmscope/
  cli.py          CLI (Typer)
  findings.py     Modelo de hallazgo y severidades
  ingest.py       M1
  extract.py      M2 + acceso seguro al rootfs
  metadata.py     Permisos, propietarios y enlaces (debugfs para ext4)
  report.py       M6
  analyzers/      M3 (registro de analizadores)
tests/            pytest
scripts/          Instalación de dependencias en WSL
docs/evidencias/  Capturas y salidas para las entregas
```
