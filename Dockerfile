# FirmScope en un contenedor: binwalk v3 y sus extractores, debugfs (e2fsprogs),
# unsquashfs y Python, sin instalar nada en el sistema del analista.
#
#   docker build -t firmscope .
#   docker run --rm --network none --cap-drop ALL --security-opt no-new-privileges \
#       -v "<carpeta con la imagen>:/entrada:ro" -v "<carpeta de salida>:/salida" \
#       firmscope analyze /entrada/<imagen> --out /salida/<análisis>
#
# Las imágenes base se pueden cambiar con --build-arg (RUST_IMAGE, BASE_IMAGE).

ARG RUST_IMAGE=rust:1-slim-bookworm
ARG BASE_IMAGE=ubuntu:24.04

# ---------------------------------------------------------------------------
# Etapa 1: binwalk v3 compilado desde crates.io. El compilador de Rust no llega
# a la imagen final.
# ---------------------------------------------------------------------------
FROM ${RUST_IMAGE} AS binwalk
ARG BINWALK_VERSION=3.1.0
RUN apt-get update \
 && apt-get install -y --no-install-recommends \
        build-essential pkg-config ca-certificates \
        libfontconfig1-dev liblzma-dev libbz2-dev zlib1g-dev \
 && rm -rf /var/lib/apt/lists/*
RUN cargo install binwalk --version "${BINWALK_VERSION}" --locked --root /opt/binwalk

# ---------------------------------------------------------------------------
# Etapa 2: imagen final
# ---------------------------------------------------------------------------
FROM ${BASE_IMAGE}
ARG SASQUATCH_TAG=sasquatch-v4.5.1-5
# Hash del .deb amd64 calculado al descargarlo el 2026-10-24 (la release no publica hashes).
ARG SASQUATCH_SHA256_AMD64=23191cb530bed01e9f00b9a28a74d03db057fb111e13ce5fb383356c1fdf7e6c
ENV DEBIAN_FRONTEND=noninteractive \
    PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1

# Extractores externos que usa binwalk y herramientas de M2 (debugfs, unsquashfs).
RUN apt-get update \
 && apt-get install -y --no-install-recommends \
        ca-certificates curl python3 python3-venv \
        e2fsprogs squashfs-tools sleuthkit \
        7zip unzip tar cpio zstd lz4 lzop unrar unyaffs cabextract srecord \
        device-tree-compiler \
        libfontconfig1 liblzma5 libbz2-1.0 zlib1g \
 && arch="$(dpkg --print-architecture)" \
 && curl -fsSL -o /tmp/sasquatch.deb \
        "https://github.com/onekey-sec/sasquatch/releases/download/${SASQUATCH_TAG}/sasquatch_1.0_${arch}.deb" \
 && if [ "$arch" = "amd64" ]; then echo "${SASQUATCH_SHA256_AMD64}  /tmp/sasquatch.deb" | sha256sum -c -; fi \
 && apt-get install -y --no-install-recommends /tmp/sasquatch.deb \
 && rm -f /tmp/sasquatch.deb \
 && apt-get purge -y curl && apt-get autoremove -y \
 && rm -rf /var/lib/apt/lists/*

COPY --from=binwalk /opt/binwalk/bin/binwalk /usr/local/bin/binwalk

# FirmScope y los extractores en Python (jffs2, UBI) en un entorno virtual.
RUN python3 -m venv /opt/venv
ENV PATH=/opt/venv/bin:$PATH
RUN pip install jefferson ubi_reader
COPY pyproject.toml README.md /src/
COPY firmscope /src/firmscope
RUN pip install /src && rm -rf /src

# El firmware es entrada no confiable: el análisis corre como usuario sin privilegios.
# La imagen oficial de ubuntu:24.04 ya trae el usuario "ubuntu" con UID 1000: se
# elimina para que "analista" tenga ese UID (el habitual del primer usuario en Linux).
RUN if id -u ubuntu >/dev/null 2>&1; then userdel --remove ubuntu; fi \
 && useradd --create-home --uid 1000 analista \
 && mkdir /extraccion && chown analista:analista /extraccion
# /extraccion: donde se extrae el firmware. Se monta un volumen de Docker ahí
# (rápido, dentro de la máquina virtual de Docker) y en /salida, la carpeta del
# usuario, solo se escriben los informes. Escribir miles de ficheros en una
# carpeta de Windows montada es muy lento.
VOLUME /extraccion
USER analista
WORKDIR /salida
ENTRYPOINT ["firmscope"]
CMD ["--help"]
