<#
.SYNOPSIS
    Ejecuta FirmScope en Docker desde Windows (sin WSL) y, opcionalmente, guarda la evidencia.

.DESCRIPTION
    Lanza la imagen "firmscope" con el análisis aislado:
      --network none                     el contenedor no tiene red
      --cap-drop ALL, no-new-privileges  sin capacidades de root
      --read-only + --tmpfs /tmp         su sistema de ficheros es de solo lectura
      la carpeta de la imagen se monta en solo lectura (:ro)

    Con -Origen, además guarda la evidencia en docs\evidencias\<fecha>-<Nombre>\ con
    el mismo formato que scripts/ejecutar-con-evidencias.sh: ficha README.md
    (SHA-256, commit, versiones, comando, duración), salida de consola e informes.

.EXAMPLE
    # Construir la imagen (una vez, o tras cambiar el código)
    docker build -t firmscope .

    # Solo analizar
    .\scripts\firmscope.ps1 -Imagen D:\firmware\rg35xx_sd.img -Nombre rg35xx-plus-stock

    # Analizar y guardar la evidencia
    .\scripts\firmscope.ps1 -Imagen D:\firmware\rg35xx_sd.img -Nombre rg35xx-plus-stock `
        -Origen "Volcado de la microSD de fábrica con Win32 Disk Imager"
#>
param(
    [Parameter(Mandatory = $true)] [string] $Imagen,
    [Parameter(Mandatory = $true)] [string] $Nombre,
    [string] $Origen = "",
    [string] $Salidas = "",
    [switch] $Conservar   # mantiene el volumen de Docker con la extracción
)

$ErrorActionPreference = "Stop"
$repo = Split-Path -Parent $PSScriptRoot
$sello = Get-Date -Format "yyyy-MM-dd-HHmm"

$entrada = (Resolve-Path -LiteralPath $Imagen).Path
$carpetaEntrada = Split-Path -Parent $entrada
$fichero = Split-Path -Leaf $entrada
if (-not $Salidas) { $Salidas = Join-Path $carpetaEntrada "firmscope-salidas" }
$out = Join-Path $Salidas "$sello-$Nombre"
New-Item -ItemType Directory -Force -Path $out | Out-Null

# La extracción va a un volumen de Docker (rápido); en $out solo quedan los informes.
$volumen = "firmscope-extraccion-$sello"
$docker = @(
    "run", "--rm", "--network", "none", "--cap-drop", "ALL",
    "--security-opt", "no-new-privileges", "--read-only", "--tmpfs", "/tmp",
    "-v", "${carpetaEntrada}:/entrada:ro", "-v", "${out}:/salida",
    "-v", "${volumen}:/extraccion",
    "firmscope", "analyze", "/entrada/$fichero", "--out", "/salida", "--extract-dir", "/extraccion"
)

# Datos del entorno para la ficha (antes de ejecutar)
$sha = ""; $commit = "desconocido"; $versiones = "desconocido"
if ($Origen) {
    Write-Host "Calculando SHA-256 de $fichero..."
    $sha = (Get-FileHash -Algorithm SHA256 -LiteralPath $entrada).Hash.ToLower()
    $commit = (git -C $repo rev-parse --short HEAD) 2>$null
    if (git -C $repo status --porcelain -- firmscope) { $commit = "$commit (con cambios sin commitear en firmscope/)" }
    $versiones = (docker run --rm --entrypoint sh firmscope -c "firmscope --version; binwalk --version; debugfs -V 2>&1 | head -1") -join ", "
}

Write-Host "> docker $($docker -join ' ')"
$inicio = Get-Date
$salida = & docker @docker 2>&1 | ForEach-Object { "$_" }
$codigo = $LASTEXITCODE
$duracion = [int]((Get-Date) - $inicio).TotalSeconds
$salida | ForEach-Object { Write-Host $_ }
Write-Host "[código de salida: $codigo · duración: ${duracion}s]"

if ($Conservar) {
    Write-Host "Extracción conservada en el volumen de Docker '$volumen' (docker volume rm $volumen para borrarla)."
} else {
    # La extracción ocupa varios GB por análisis; los informes ya están en $out.
    docker volume rm $volumen 2>$null | Out-Null
}

if ($Origen) {
    $evid = Join-Path $repo "docs\evidencias\$sello-$Nombre"
    New-Item -ItemType Directory -Force -Path (Join-Path $evid "capturas") | Out-Null
    New-Item -ItemType File -Force -Path (Join-Path $evid "capturas\.gitkeep") | Out-Null
    @("> docker $($docker -join ' ')") + $salida + "[código de salida: $codigo · duración: ${duracion}s]" |
        Set-Content -Encoding UTF8 (Join-Path $evid "salida.txt")
    foreach ($f in "report.json", "report.md", "report.html", "binwalk.json") {
        $p = Join-Path $out $f
        if (Test-Path $p) { Copy-Item $p $evid }
    }
    $estado = switch ($codigo) { 0 { "correcto" } 2 { "con errores (no se localizó ningún rootfs Linux)" } default { "fallido (código $codigo)" } }
    $resumen = "sin informe"
    $json = Join-Path $out "report.json"
    if (Test-Path $json) {
        $s = (Get-Content -Raw -Encoding UTF8 $json | ConvertFrom-Json).summary
        $resumen = ($s.PSObject.Properties | ForEach-Object { "$($_.Name): $($_.Value)" }) -join ", "
    }
    $tamano = (Get-Item -LiteralPath $entrada).Length
    $ficha = @"
# Ejecución $($sello.Substring(0,10)) $($sello.Substring(11,2)):$($sello.Substring(13,2)) · $Nombre

## Entrada
- **Fichero:** $fichero
- **Origen:** $Origen
- **Versión del firmware:** desconocido
- **Tamaño:** $tamano bytes
- **SHA-256:** $sha

## Entorno
- **Commit de la herramienta:** $commit
- **Versiones (imagen Docker):** $versiones
- **Sistema:** Windows + Docker (contenedor sin red, sin capacidades, solo lectura)

## Comando
``````
docker $($docker -join ' ')
``````

## Resultado
- **Estado:** $estado
- **Duración:** $duracion s
- **Resumen de hallazgos:** $resumen

## Observaciones
<!-- Revisar a mano: falsos positivos, fallos de la herramienta, diferencias con ejecuciones anteriores -->
"@
    Set-Content -Encoding UTF8 -Path (Join-Path $evid "README.md") -Value $ficha
    Write-Host ""
    Write-Host "Evidencia guardada en: docs\evidencias\$sello-$Nombre"
    Write-Host "Revisa la ficha y añade capturas del dashboard en capturas\."
}
Write-Host "Informes: $out  (abre report.html con doble clic)"
exit $codigo
