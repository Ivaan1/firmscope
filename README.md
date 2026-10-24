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
| M2 · Extracción | binwalk v3 recursivo y localización del/los rootfs Linux | ✅ Base implementada |
| M3 · Análisis estático | Analizadores registrables sobre el rootfs | 🟡 Registro preparado, sin reglas todavía |
| M4 · Análisis OTA | Mecanismo de actualización del firmware | ⏳ Pendiente |
| M5 · Triaje con IA | Priorización asistida de hallazgos (opcional) | ⏳ Pendiente |
| M6 · Informe | JSON y Markdown ordenados por severidad | ✅ JSON + Markdown · HTML y dashboard en la entrega final |

## Requisitos

- Python 3.10 o superior.
- **binwalk v3** (la versión en Rust). La v2 en Python tiene otra CLI y no es compatible.
  Solo hace falta para analizar imágenes; con un rootfs ya extraído no se usa.

### Instalar binwalk v3

binwalk v3 funciona mejor en Linux. En Windows se recomienda usar WSL (Ubuntu).

```bash
# Dependencias de compilación (Debian/Ubuntu)
sudo apt install build-essential libfontconfig1-dev liblzma-dev
# Rust y binwalk
curl --proto '=https' --tlsv1.2 -sSf https://sh.rustup.rs | sh
cargo install binwalk
```

Para que binwalk pueda extraer todos los formatos (squashfs, ext4, ubi, jffs2...)
necesita herramientas externas. El repositorio oficial
([ReFirmLabs/binwalk](https://github.com/ReFirmLabs/binwalk)) incluye un script que las
instala: `dependencies/ubuntu.sh`. También hay una imagen Docker oficial con todo incluido.

Comprueba la versión:

```bash
binwalk --version
```

Si binwalk no está en el `PATH`, indica su ruta en la variable `FIRMSCOPE_BINWALK`.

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
  report.py       M6
  analyzers/      M3 (registro de analizadores)
tests/            pytest
docs/evidencias/  Capturas y salidas para las entregas
```
