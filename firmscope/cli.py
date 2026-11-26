"""CLI de FirmScope."""

from __future__ import annotations

from pathlib import Path

import typer

from firmscope import __version__
from firmscope import analyzers
from firmscope.extract import DEFAULT_TIMEOUT, BinwalkError, extract, locate_rootfs
from firmscope.ingest import KIND_IMAGE, IngestError, ingest
from firmscope.disk import mount_points
from firmscope.metadata import SOURCE_DEBUGFS, ExtSource, collect_metadata
from firmscope.report import build_report, write_json, write_markdown, write_metadata
from firmscope.report_html import write_html

app = typer.Typer(
    help="FirmScope: análisis de seguridad de firmware de consolas portátiles clon.",
    no_args_is_help=True,
    add_completion=False,
)


def _version(value: bool) -> None:
    if value:
        typer.echo(f"FirmScope {__version__}")
        raise typer.Exit()


@app.callback()
def main(
    version: bool = typer.Option(False, "--version", callback=_version, is_eager=True, help="Muestra la versión."),
) -> None:
    """FirmScope: análisis de seguridad de firmware de consolas portátiles clon."""


def _ext_source(extraction: dict | None, rootfs: Path) -> ExtSource | None:
    """Imagen ext de la que sale el rootfs, si la extracción la conoce (imágenes de disco)."""
    src = (extraction or {}).get("ext_sources", {}).get(str(rootfs))
    if not src:
        return None
    return ExtSource(image=Path(src["image"]), offset=src["offset"], subpath=src["subpath"])


def _auxiliary_contexts(extraction: dict, main: analyzers.RootfsContext, out: Path, start: int) -> list:
    """Particiones auxiliares (appfs, datos...) montadas donde diga el fstab del rootfs."""
    fstab = (main.read("/etc/fstab") or b"").decode("utf-8", "replace")
    boot = [e.path for e in main.entries() if e.kind == "file" and (
        e.path.startswith(("/etc/init.d/", "/etc/rc")) or e.path.endswith(".mount")
        and e.path.startswith(("/etc/systemd/", "/lib/systemd/", "/usr/lib/systemd/")))]
    scripts = [(main.read(p, max_bytes=512 * 1024) or b"").decode("utf-8", "replace") for p in boot]
    mounts = mount_points(fstab, extraction.get("partitions", []), scripts)
    contexts = []
    for i, aux in enumerate(extraction["auxiliary"], start=start):
        path = Path(aux["path"])
        mount = mounts.get(aux["index"])
        origin = "según /etc/fstab o los scripts de arranque"
        if mount is None:
            # Sin entrada en fstab no se sabe dónde se monta: ruta inventada y visible como tal.
            mount, origin = f"/particion-{path.name}", "punto de montaje desconocido"
        meta = collect_metadata(path, source=_ext_source(extraction, path))
        typer.echo(f"[M2] partición auxiliar p{aux['index']} '{aux['name']}' en {mount} ({origin}), "
                   f"{len(meta.entries)} entradas")
        for warning in meta.warnings:
            typer.secho(f"Aviso: {warning}", fg=typer.colors.YELLOW, err=True)
        write_metadata(meta, out / f"metadata-{i}.json")
        contexts.append(analyzers.RootfsContext(path, meta, mount=mount))
    return contexts


@app.command()
def analyze(
    entrada: Path = typer.Argument(..., exists=True, help="Imagen de firmware o directorio con el rootfs ya extraído."),
    out: Path = typer.Option(..., "--out", "-o", help="Directorio de salida (informes y extracción)."),
    timeout: int = typer.Option(DEFAULT_TIMEOUT, help="Tiempo máximo de binwalk, en segundos."),
    extract_dir: Path | None = typer.Option(
        None, "--extract-dir",
        help="Dónde extraer (por defecto <out>/extracted). En Docker conviene un volumen "
             "propio: escribir miles de ficheros en una carpeta de Windows montada es muy lento.",
    ),
) -> None:
    """Ingesta, extracción, análisis estático e informe."""
    extracted = extract_dir or out / "extracted"
    out.mkdir(parents=True, exist_ok=True)

    try:
        info = ingest(entrada)
    except IngestError as exc:
        typer.secho(f"Error de ingesta: {exc}", fg=typer.colors.RED, err=True)
        raise typer.Exit(1)
    typer.echo(f"[M1] {info.kind}: {info.path} ({info.file_type})")
    if info.sha256:
        typer.echo(f"     SHA-256 {info.sha256}")

    extraction = None
    if info.kind == KIND_IMAGE:
        typer.echo("[M2] Extrayendo...")
        try:
            result = extract(
                entrada, extracted, timeout=timeout, log_path=out / "binwalk.json",
                progress=lambda p: typer.echo(
                    f"[M2] Extrayendo p{p.index} '{p.name}' ({p.fs}, {p.size / 2**20:,.0f} MiB)..."),
            )
        except BinwalkError as exc:
            typer.secho(f"Error de extracción: {exc}", fg=typer.colors.RED, err=True)
            raise typer.Exit(1)
        extraction = result.to_dict()
        rootfs = [Path(p) for p in result.rootfs]
        if result.method == "particiones":
            typer.echo(f"[M2] Imagen de disco con {len(result.partitions)} particiones (sin binwalk):")
            for part in result.partitions:
                size = part["size"] / 2**20
                name = f" '{part['name']}'" if part["name"] else ""
                typer.echo(f"     p{part['index']}{name}: {part['fs']}, {size:,.0f} MiB -> {part['action']}")
        else:
            typer.echo(f"[M2] binwalk {result.binwalk_version}")
        for warning in result.warnings:
            typer.secho(f"Aviso: {warning}", fg=typer.colors.YELLOW, err=True)
        if result.missing_tools:
            typer.secho(
                "Aviso: a binwalk le faltan extractores: " + ", ".join(result.missing_tools)
                + " (ver scripts/instalar-dependencias-wsl.sh)",
                fg=typer.colors.YELLOW, err=True,
            )
        for failed in result.failed_extractions:
            typer.secho(f"Aviso: binwalk no pudo extraer {failed}", fg=typer.colors.YELLOW, err=True)
    else:
        rootfs = locate_rootfs(entrada)

    contexts = []
    for i, r in enumerate(rootfs):
        meta = collect_metadata(
            r,
            extraction_root=extracted if info.kind == KIND_IMAGE else None,
            trusted_images=[info.path] if info.kind == KIND_IMAGE else (),
            source=_ext_source(extraction, r),
        )
        origin = f"debugfs sobre {meta.image}" if meta.source == SOURCE_DEBUGFS else "disco"
        typer.echo(f"[M2] rootfs: {r} (metadatos: {origin}, {len(meta.entries)} entradas)")
        for warning in meta.warnings:
            typer.secho(f"Aviso: {warning}", fg=typer.colors.YELLOW, err=True)
        write_metadata(meta, out / f"metadata-{i}.json")
        contexts.append(analyzers.RootfsContext(r, meta))

    if extraction and extraction.get("auxiliary") and contexts:
        contexts += _auxiliary_contexts(extraction, contexts[0], out, start=len(contexts))

    typer.echo(f"[M3] Analizadores registrados: {len(analyzers.REGISTRY)}")
    findings, errors = analyzers.run_analyzers(contexts)

    report = build_report(
        ingest=info.to_dict(),
        findings=findings,
        rootfs=[{"path": str(c.path), "mount": c.mount, **c.meta.summary()} for c in contexts],
        extraction=extraction,
        analyzers=list(analyzers.REGISTRY),
        errors=errors,
    )
    json_path = write_json(report, out / "report.json")
    md_path = write_markdown(report, out / "report.md")
    html_path = write_html(report, out / "report.html")
    typer.echo(f"[M6] {report['summary']['total']} hallazgos -> {json_path} , {md_path}")
    typer.echo(f"[M6] Dashboard: {html_path}")

    if not rootfs:
        typer.secho("Aviso: no se localizó ningún rootfs Linux.", fg=typer.colors.YELLOW, err=True)
        raise typer.Exit(2)


if __name__ == "__main__":
    app()
