# Evidencias de ejecución

Cada carpeta corresponde a una ejecución real de FirmScope. Contiene la ficha (`README.md`, con el
SHA-256 de la entrada, el commit, las versiones, el comando y la revisión manual), la salida de
consola (`salida.txt`) y los informes (`report.json`, `report.md` y, desde el 26/11, el dashboard
`report.html`).

Las imágenes de firmware y las extracciones no se suben nunca. Los volcados técnicos grandes
(`binwalk.json` y el inventario `metadata-N.json`) se guardan en local y están disponibles bajo
petición.

## Anbernic RG35XX Plus · volcado de la microSD de fábrica (`rg35xx-plus/`)

| Ejecución | Hallazgos | Qué demuestra |
|---|---|---|
| 24/11 15:15 | 0 | binwalk se queda sin memoria con un volcado de 16 GB y sale con código 0: informe vacío |
| 24/11 17:15 | 1.266 | Primera ejecución completa con extracción por particiones: 89 % de falsos positivos |
| 24/11 17:32 | 120 | Tras filtrar código de terceros y exigir claves completas (solo rootfs) |
| 26/11 21:35 | 475 | Con las particiones auxiliares: 250 falsos positivos en traducciones; imagen leída desde el disco de Windows |
| 27/11 00:44 | 230 | **Ejecución final:** 7 falsos positivos (precisión del 97 %) |
| 27/11 00:53 | 231 | La misma consola tras RixelHK: una clave WiFi más (nombre de red anonimizado) |

## Miyoo Mini Plus · firmware oficial 0628 (`miyoo-mini-plus/`)

| Ejecución | Hallazgos | Qué demuestra |
|---|---|---|
| 28/11 19:10 | 4 | Camino de binwalk con squashfs: telnet, hash de root en passwd y consola sin contraseña |
| 28/11 19:26 (v2) | 4 (1 crítico) | `telnetd -l sh` pasa a crítico: shell de root sin autenticación |
| 28/11 20:06 (v3) | 4 | Permisos leídos de la imagen con unsquashfs (sin cambios en este firmware) |

## Evaluación ciega con fallos sembrados por Codex (`evaluacion-ciega/`)

Procedimiento, prompts y resultados detallados en [`evaluacion-ciega/README.md`](evaluacion-ciega/README.md).
Cada carpeta de ronda incluye la clave de respuestas de Codex (`esperado.json`), su resumen
(`cambios.md`) y las diferencias con el original (`diff.txt`).

| Ejecución | Resultado |
|---|---|
| `ronda-1/` 19:50 | Codex se negó a sembrar vulnerabilidades: solo 3 señuelos, 1 da falso positivo |
| `ronda-2/` 19:57 | Solo reglas: 2 de 10 |
| `ronda-2/` 20:06 (fix) | Tras corregir la pérdida de permisos en squashfs: 3 de 10 |
| `ronda-2/` 20:40 (ai-d) | Reglas + IA, no ciega (M5 se escribió tras ver la clave): 6 de 10 |
| `ronda-3/` 20:51 | **FirmScope completo, ciega:** 5 de 10 y 0 de 3 señuelos |
| `m5-fallo-seguro/` | El proveedor de IA falla (503 saturado, 404 modelo retirado, timeout) y el informe se genera igual |

## Revisión externa (`revision-externa/`)

Revisión del repositorio entero por Codex en modo de solo lectura, frente al planteamiento y a
los requisitos de la entrega. `prompt.md` es el prompt exacto; `2026-11-29-revision-1.md`, la
primera revisión, que no recibió la memoria (nota provisional 6,8). Los fallos que encontró se
corrigieron el mismo día (memoria, tablas 1.4 y 3.3). `2026-11-29-revision-2.md` es la segunda,
con la memoria: nota orientativa 7,6.
