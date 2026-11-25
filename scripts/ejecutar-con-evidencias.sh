#!/usr/bin/env bash
# Ejecuta FirmScope sobre una entrada y guarda la evidencia en docs/evidencias/.
#
# Uso:
#   bash scripts/ejecutar-con-evidencias.sh <imagen|rootfs> <nombre-corto> "<origen>" [opciones de firmscope...]
# Ejemplo:
#   bash scripts/ejecutar-con-evidencias.sh ~/firmware/rg35xx-plus.img rg35xx-plus-stock \
#       "Volcado de la microSD de fábrica con Win32 Disk Imager"
#
# La extracción va a ~/firmscope-salidas/ (fuera del repo) y se borra al terminar
# (FIRMSCOPE_CONSERVAR=1 para conservarla). Al repo solo se copian la salida de
# consola, los informes (JSON, Markdown y el dashboard HTML) y una ficha README.md.
set -uo pipefail

if [[ $# -lt 3 ]]; then
    sed -n 2,10p "$0"
    exit 64
fi

entrada="$1"; nombre="$2"; origen="$3"; shift 3
repo="$(cd "$(dirname "$0")/.." && pwd)"
sello="$(date +%Y-%m-%d-%H%M)"
evid="$repo/docs/evidencias/$sello-$nombre"
out="${FIRMSCOPE_SALIDAS:-$HOME/firmscope-salidas}/$sello-$nombre"

if [[ ! -e "$entrada" ]]; then
    echo "No existe la entrada: $entrada" >&2
    exit 66
fi
mkdir -p "$evid" "$out"

# 1. Entorno y entrada
commit="$(git -C "$repo" rev-parse --short HEAD)"
if [[ -n "$(git -C "$repo" status --porcelain -- firmscope)" ]]; then
    commit="$commit (con cambios sin commitear en firmscope/)"
fi
version="$(firmscope --version 2>/dev/null || echo desconocida)"
binwalk_v="$(${FIRMSCOPE_BINWALK:-binwalk} --version 2>/dev/null | head -1 || true)"
python_v="$(python --version 2>&1)"
so="$( (. /etc/os-release 2>/dev/null && echo "$PRETTY_NAME") || uname -sr)"
grep -qi microsoft /proc/version 2>/dev/null && so="$so (WSL)"

if [[ -f "$entrada" ]]; then
    fichero="$(basename "$entrada")"
    tamano="$(stat -c %s "$entrada") bytes"
    echo "Calculando SHA-256 de $fichero..."
    sha="$(sha256sum "$entrada" | cut -d' ' -f1)"
else
    fichero="$(basename "$entrada") (directorio con el rootfs ya extraído)"
    tamano="$(du -sb "$entrada" | cut -f1) bytes"
    sha="no aplica (directorio)"
fi

# 2. Ejecución, con stdout y stderr en salida.txt
cmd=(firmscope analyze "$entrada" --out "$out" "$@")
echo "\$ ${cmd[*]}" | tee "$evid/salida.txt"
inicio=$(date +%s)
"${cmd[@]}" 2>&1 | tee -a "$evid/salida.txt"
codigo=${PIPESTATUS[0]}
duracion=$(( $(date +%s) - inicio ))
echo "[código de salida: $codigo · duración: ${duracion}s]" | tee -a "$evid/salida.txt"

case $codigo in
    0) estado="correcto" ;;
    2) estado="con errores (no se localizó ningún rootfs Linux)" ;;
    *) estado="fallido (código $codigo)" ;;
esac

# 3. Informes (los metadatos solo si no son enormes)
for f in report.json report.md report.html binwalk.json; do
    [[ -f "$out/$f" ]] && cp "$out/$f" "$evid/"
done
for f in "$out"/metadata-*.json; do
    [[ -f "$f" ]] || continue
    if [[ $(stat -c %s "$f") -le 5242880 ]]; then cp "$f" "$evid/"; fi
done
mkdir -p "$evid/capturas"
touch "$evid/capturas/.gitkeep"

resumen="sin informe"
if [[ -f "$out/report.json" ]]; then
    resumen="$(python - "$out/report.json" <<'EOF'
import json, sys
s = json.load(open(sys.argv[1], encoding="utf-8"))["summary"]
print(", ".join(f"{k}: {v}" for k, v in s.items()))
EOF
)"
fi

# 4. Ficha (los campos que no se pueden saber quedan como "desconocido")
cat > "$evid/README.md" <<EOF
# Ejecución ${sello:0:10} ${sello:11:2}:${sello:13:2} · $nombre

## Entrada
- **Fichero:** $fichero
- **Origen:** $origen
- **Versión del firmware:** desconocido
- **Tamaño:** $tamano
- **SHA-256:** $sha

## Entorno
- **Commit de la herramienta:** $commit
- **Versión de la herramienta:** $version
- **Herramientas externas:** ${binwalk_v:-binwalk no encontrado}
- **Sistema:** $so, $python_v

## Comando
\`\`\`
firmscope analyze <entrada> --out <salida> $*
\`\`\`
(entrada: \`$entrada\` · salida: \`$out\`)

## Resultado
- **Estado:** $estado
- **Duración:** $duracion s
- **Resumen de hallazgos:** $resumen

## Observaciones
<!-- Revisar a mano: falsos positivos, fallos de la herramienta, diferencias con ejecuciones anteriores -->
EOF

# 5. La extracción ocupa varios GB por análisis dentro del disco de WSL, que no se
#    encoge solo: se borra salvo que se pida conservarla (FIRMSCOPE_CONSERVAR=1).
#    Los informes ya están copiados en la carpeta de evidencias.
if [[ "${FIRMSCOPE_CONSERVAR:-0}" != "1" ]]; then
    rm -rf "$out/extracted"
    extraccion="borrada para no llenar el disco (FIRMSCOPE_CONSERVAR=1 para conservarla)"
else
    extraccion="$out"
fi

echo
echo "Evidencia guardada en: ${evid#"$repo"/}"
echo "Extracción: $extraccion"
echo "Espacio libre: $(df -h "$HOME" | awk 'NR==2 {print $4}')"
echo "Revisa la ficha (versión del firmware y observaciones) y añade capturas en capturas/."
exit "$codigo"
