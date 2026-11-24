#!/usr/bin/env bash
# Instala binwalk v3 y los extractores externos que necesita, en Ubuntu/WSL.
#
# binwalk v3 solo sabe extraer por sí mismo unos pocos formatos (gzip, xz,
# MBR...). Para squashfs, ext4, FAT, jffs2, ubi, zip, etc. llama a programas
# externos, y si no están lo deja en su log y sigue como si nada.
#
# Basado en dependencies/ubuntu.sh del repositorio oficial de binwalk, sin
# las herramientas para formatos que aquí no importan (QNX, DMG de Apple).
#
# Uso:  bash scripts/instalar-dependencias-wsl.sh
# Pide la contraseña de sudo para apt y dpkg.
set -euo pipefail

SASQUATCH_TAG="sasquatch-v4.5.1-5"
# Hash del .deb amd64 calculado al descargarlo el 2026-10-24 (la release no publica hashes).
SASQUATCH_SHA256_AMD64="23191cb530bed01e9f00b9a28a74d03db057fb111e13ce5fb383356c1fdf7e6c"

echo "==> Paquetes de apt"
sudo apt-get update
sudo DEBIAN_FRONTEND=noninteractive apt-get install -y \
    build-essential pkg-config git curl \
    python3-venv python3-pip pipx \
    7zip 7zip-standalone unzip tar cpio \
    sleuthkit e2fsprogs squashfs-tools \
    zstd lz4 lzop unrar unyaffs cabextract srecord \
    device-tree-compiler \
    liblzo2-dev libucl-dev liblz4-dev libbz2-dev zlib1g-dev \
    liblzma-dev libzstd-dev libssl-dev libfontconfig1-dev

echo "==> sasquatch (extractor de squashfs, incluidas las variantes de fabricante)"
if ! command -v sasquatch >/dev/null; then
    arch="$(dpkg --print-architecture)"
    tmp="$(mktemp -d)"
    curl -fsSL -o "$tmp/sasquatch.deb" \
        "https://github.com/onekey-sec/sasquatch/releases/download/${SASQUATCH_TAG}/sasquatch_1.0_${arch}.deb"
    if [ "$arch" = "amd64" ]; then
        echo "${SASQUATCH_SHA256_AMD64}  $tmp/sasquatch.deb" | sha256sum -c -
    else
        echo "Aviso: no hay hash fijado para $arch; se instala sin verificar."
    fi
    sudo dpkg -i "$tmp/sasquatch.deb"
    rm -rf "$tmp"
fi

echo "==> Extractores en Python (jffs2 y UBI) con pipx"
pipx ensurepath >/dev/null
pipx install jefferson || pipx upgrade jefferson
pipx install ubi_reader || pipx upgrade ubi_reader

echo "==> binwalk v3 (Rust)"
if ! command -v cargo >/dev/null; then
    if [ -f "$HOME/.cargo/env" ]; then
        # shellcheck disable=SC1091
        source "$HOME/.cargo/env"
    else
        curl --proto '=https' --tlsv1.2 -sSf https://sh.rustup.rs | sh -s -- -y
        # shellcheck disable=SC1091
        source "$HOME/.cargo/env"
    fi
fi
if ! binwalk --version 2>/dev/null | grep -q '^binwalk 3'; then
    cargo install binwalk
fi

echo
echo "==> Comprobación"
binwalk --version
for t in sasquatch tsk_recover 7z 7zzs jefferson ubireader_extract_images dtc; do
    printf "  %-26s %s\n" "$t" "$(command -v "$t" || echo 'FALTA')"
done
echo
echo "Abre una terminal nueva (o ejecuta 'source ~/.bashrc') para que el PATH incluya ~/.cargo/bin y ~/.local/bin."
