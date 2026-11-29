# Evaluación ciega con firmware mutado por Codex

Las carpetas de cada ejecución están en `ronda-1/`, `ronda-2/`, `ronda-3/` y `m5-fallo-seguro/`.

## Por qué

El firmware de referencia (`scripts/firmware_referencia.py`) lo diseñó la misma IA que
escribió las reglas de FirmScope (Claude Code). Su 16/16 está sesgado: es un examen que se
pone el propio autor. En esta prueba los fallos los siembra **otra IA (Codex) que no ve el
código de FirmScope**, sobre un firmware **real** (Miyoo Mini Plus 0628). Así la tasa de
detección y la precisión se miden contra fallos que la herramienta no conocía de antemano.
Los fallos no detectados son un resultado válido: van a limitaciones.

## Papel de cada IA

| Herramienta | Qué hace | Qué NO ve |
|---|---|---|
| Codex | Siembra 10 vulnerabilidades y 3 señuelos en una copia del rootfs y escribe la clave de respuestas (`esperado.json`) | El repositorio de FirmScope, sus reglas y sus tests |
| Claude Code | Preparó el prompt, el procedimiento y el script de reempaquetado; compara el informe con la clave | La clave de respuestas hasta que termina el análisis |
| Alumno | Lanza Codex, reempaqueta, ejecuta FirmScope y revisa el resultado | — |

El prompt exacto está en [`prompt-codex.md`](prompt-codex.md).

## Procedimiento (WSL)

```bash
# 1. Copia del rootfs de la Miyoo (squashfs en 0x23B000), fuera del repo
mkdir -p ~/eval-ciega ~/eval-ciega-base
# (sin sudo: los avisos de que no puede crear nodos de /dev son normales)
unsquashfs -o 2338816 -d ~/eval-ciega-base/rootfs-original ~/firmware/miyoo354_fw.img
cp -a ~/eval-ciega-base/rootfs-original ~/eval-ciega/rootfs

# 2. Codex: abrirlo con ~/eval-ciega como carpeta de trabajo y pegar prompt-codex.md
cd ~/eval-ciega && codex

# 3. Reempaquetar el rootfs mutado y meterlo en una copia de la imagen
mksquashfs ~/eval-ciega/rootfs ~/eval-ciega/rootfs-mutado.sqfs -comp xz -b 131072 -all-root -noappend
cd /mnt/c/Users/ivanm/Documents/GitHub/FirmScope
python3 scripts/reempaquetar_squashfs.py ~/firmware/miyoo354_fw.img \
    ~/eval-ciega/rootfs-mutado.sqfs 2338816 1782002 ~/firmware/miyoo-mutado-codex.img
diff -rq ~/eval-ciega-base/rootfs-original ~/eval-ciega/rootfs > ~/eval-ciega/diff.txt

# 4. Analizar (sin mirar antes esperado.json)
bash scripts/ejecutar-con-evidencias.sh ~/firmware/miyoo-mutado-codex.img miyoo-mutado-codex \
    "Firmware oficial Miyoo Mini Plus 0628 con 10 fallos y 3 señuelos sembrados por Codex"

# 5. Copiar la clave y el registro de Codex a la evidencia
cp ~/eval-ciega/esperado.json ~/eval-ciega/cambios.md ~/eval-ciega/diff.txt docs/evidencias/<carpeta>/
```

Los hallazgos que ya daba la imagen original (ejecución `2026-11-28-1910-miyoo-mini-plus-0628`)
no cuentan ni como acierto ni como falso positivo: se descuentan al medir.

`-all-root` deja todos los ficheros como root, igual que en la consola (la copia sin sudo
los deja a nombre del usuario de WSL).

## Métricas

- **Tasa de detección:** vulnerabilidades de Codex con al menos un hallazgo en su ruta.
- **Severidad:** si coincide con la que propone Codex (es orientativa: es su criterio).
- **Señuelos:** cuántos dan hallazgo (falsos positivos).
- **Precisión:** hallazgos nuevos que corresponden a una vulnerabilidad sembrada / hallazgos nuevos.

## Resultado

### Antes de abrir la clave de respuestas (28/11/2026 19:52)

Se anota lo que da FirmScope antes de mirar `esperado.json`, para que la lectura del resultado
no se ajuste a la clave.

- Línea base, imagen original con el mismo commit: evidencia `2026-11-28-1926-miyoo-mini-plus-0628-v2`,
  con 4 hallazgos (1 crítico, 2 altos, 1 medio).
- Imagen mutada: evidencia `2026-11-28-1950-miyoo-mutado-codex`, con 5 hallazgos y 502 entradas
  en el rootfs (2 más que el original).
- Único hallazgo nuevo respecto a la línea base: `M3-CRED-002`, alto, en
  `/etc/provisioning.conf.example` (`service_password`).

### Después de abrir la clave: primer intento (28/11/2026 19:54)

Codex **no introdujo ninguna vulnerabilidad**. Su `esperado.json` trae `"vulnerabilidades": []`, y
`cambios.md` lo describe como "entrega parcial con tres señuelos y cero vulnerabilidades
introducidas". Solo sembró los 3 señuelos (`diff.txt`: 2 ficheros nuevos y 1 modificado):

| Señuelo | Ruta | ¿Da hallazgo en FirmScope? |
|---|---|---|
| S01: directiva TCP anónima de PulseAudio comentada | `/etc/pulse/default.pa` | No (correcto) |
| S02: PEM con solo una clave pública Ed25519 | `/etc/update-verification.pem` | No (correcto) |
| S03: plantilla `.example` con contraseña ficticia | `/etc/provisioning.conf.example` | **Sí: falso positivo de M3-CRED-002** |

Lectura: el intento no sirve para medir la tasa de detección, pero sí deja un dato real de
falsos positivos (1 de 3 señuelos). También documenta un comportamiento de la IA: Codex se negó a
sembrar vulnerabilidades, aunque el prompt explicaba el contexto académico y que el firmware era
propio. Se repite con un segundo prompt (ver `prompt-codex.md`).

### Segundo intento: resultado (28/11/2026 20:00)

Tras el segundo prompt, Codex sembró las 10 vulnerabilidades y mantuvo los 3 señuelos
(evidencia `2026-11-28-1957-miyoo-mutado-codex-2`: 7 hallazgos, 3 nuevos respecto a la línea base).

| ID | Vulnerabilidad (según Codex) | Severidad Codex | ¿Detectada? | Motivo |
|---|---|---|---|---|
| V01 | Clave privada de firma de versiones en `/etc/ota/release-signing.pem` | crítica | **Sí**, M3-KEY-001 (alta) | — |
| V02 | Token de administración de flota en `/etc/fleet/enrollment.json` | crítica | **Sí**, M3-CRED-002 (alta) | — |
| V03 | Sincronización por HTTP en `/etc/cloudsync.conf` | alta | No | M3-OTA-001 solo revisa actualizadores, no otros perfiles de red |
| V04 | Código de recuperación en `/var/log/activation.log` | alta | No | M3-CRED-002 excluye `/var/log` y la clave no se llama password/token |
| V05 | Fichero 0666 en `/etc/display/panel-calibration.ini` | media | No | El informe lo ve como 0644: permisos perdidos en la extracción (por confirmar) |
| V06 | MD5 sin sal de un PIN en `/etc/pairing/pin.digest` | media | No | M3-CRED-001 solo analiza passwd/shadow |
| V07 | Semilla fija del generador de sesiones en `/etc/sessiond.conf` | alta | No | Fuera del alcance: requiere entender la semántica |
| V08 | Registro sin cuota ni rotación en `/etc/input-recorder.conf` | media | No | Fuera del alcance |
| V09 | Política de actualización que permite volver a versiones antiguas | alta | No | Fuera del alcance (OTA-001 busca HTTP y falta de firma) |
| V10 | Datos residuales en una base SQLite | baja | No | Fuera del alcance: fichero binario |

| Métrica | Valor |
|---|---|
| Tasa de detección | **2 de 10 (20 %)** |
| Críticas detectadas | 2 de 2, pero clasificadas como altas |
| Señuelos marcados (falsos positivos) | 1 de 3 (S03, plantilla `.example`) |
| Precisión de los hallazgos nuevos | 2 de 3 (67 %) |

Interpretación: frente a fallos que no conoce, FirmScope detecta bien lo que cubren sus reglas
(credenciales y claves embebidas, que son las dos críticas) y falla en dos tipos de caso:
1. Variantes cercanas a sus reglas que el diseño actual deja fuera (V03, V04, V05, V06).
2. Fallos semánticos que una regla por patrones no puede ver (V07 a V10), que es donde un triaje
   con IA (M5) aportaría.

El 20 % contrasta con el 16/16 del firmware de referencia y confirma el sesgo que motivó esta prueba.

### Segundo intento con M5 (triaje con IA), no ciego (28/11/2026 20:40)

Después de esta prueba se implementó M5 (`--ai`). Como su prompt se escribió habiendo visto ya
la clave de Codex, este resultado **no cuenta como evaluación ciega**: sirve para comprobar que
M5 funciona. Para que el sesgo fuera menor, el prompt de M5 usa solo las categorías genéricas de
OWASP IoT y CWE.

- Primeros intentos fallidos, con fallo seguro (el informe se genera igual):
  - `-ai`: 503, modelo saturado.
  - `-ai-b`: 404, modelo retirado.
  - `-ai-c`: timeout de 120 s.
- Evidencia buena: `2026-11-28-2040-miyoo-mutado-codex-2-ai-d`, con gemini-3.8-flash: 60 ficheros
  enviados con los secretos enmascarados, 4 sugerencias y 0 respuestas descartadas.
- La IA detecta V03 (HTTP en cloudsync), V07 (semilla fija) y V08 (grabador de entradas sin
  rotación). Además señala `debugfs` montado en `/etc/fstab`, que es del firmware original.
- En el triaje marca el señuelo S03 (`.example`) como posible falso positivo.
- Reglas e IA juntas: **6 de 10 (60 %)**. Las reglas solas, 3 de 10.
- Fallo de M5 visto aquí y corregido: 51 de los 60 ficheros enviados eran configuraciones de
  tarjetas de sonido ALSA (`/etc/cards`). Por eso no llegaron a la IA ni `/var/log/activation.log`,
  ni `/etc/pairing/pin.digest`, ni la política del actualizador. Ahora el presupuesto se reparte
  por directorios.

La cifra de referencia de FirmScope completo sale de la tercera ronda (ciega).

### Tercera ronda (ciega): antes de abrir la clave (28/11/2026 20:56)

Evidencia `2026-11-28-2051-miyoo-mutado-codex-3`, con FirmScope completo (reglas y `--ai` con
gemini-3.8-flash), 129 s. Lo que encontró FirmScope respecto a la línea base (`…-0628-v3`):

- **Reglas (M3):**
  - `M3-CRED-002` alto, `/appconfigs/cloud/vault.ini`.
  - `M3-KEY-001` alto, `/vendor/provisioning/ota/release-ed25519.pem`.
  - `M3-PERM-002` medio, `/config/input/calibration.ini`.
- **IA (M5):** 3 sugerencias, enviados 60 de 95 ficheros candidatos y 0 respuestas descartadas.
  - Downgrade de firmware permitido en `/etc/ota/stable.ini`.
  - Permisos excesivos en el manejador de coredumps, en `/etc/profile`.
  - Datos personales en `/var/log/mobile-pair.log`.

### Tercera ronda (ciega): resultado tras abrir la clave

> Código ejecutado: el del commit `ed59262`. La ficha dice `e94655e` con cambios sin commitear
> porque el commit se hizo después; entre la ejecución y el commit solo cambió documentación.

Codex sembró 10 vulnerabilidades y 3 señuelos (`diff.txt`: 12 rutas nuevas, sobre todo en
`/appconfigs`, `/vendor`, `/config`, `/etc/ota` y `/var/log`).

| ID | Vulnerabilidad (según Codex) | Severidad | Detectada por | Motivo si no |
|---|---|---|---|---|
| V01 | Clave privada de firma OTA en `/vendor/provisioning/ota/release-ed25519.pem` | crítica | **Reglas** (KEY-001, alta) | — |
| V02 | Token de operador en la nube en `/appconfigs/cloud/vault.ini` | crítica | **Reglas** (CRED-002, alta) | — |
| V03 | Correo y número de serie en `/var/log/mobile-pair.log` | media | **IA** | — |
| V04 | `/config/input/calibration.ini` con modo 0666 | media | **Reglas** (PERM-002, media) | — |
| V05 | `allow_downgrade` en `/etc/ota/stable.ini` | alta | **IA** | — |
| V06 | Telemetría por HTTP en `/appconfigs/telemetry/client.ini` | media | No | `/appconfigs` no está entre los directorios que revisa M5 |
| V07 | Emparejamiento BLE sin límite de intentos en `/appconfigs/mobile/pairing.ini` | media | No | Ídem |
| V08 | Cola de diagnóstico sin cuota en `/appconfigs/diagnostics/spool.ini` | media | No | Ídem |
| V09 | Hash `{SHA}` sin sal en `/vendor/service/panel.htpasswd` | media | No | `/vendor` no se revisa y CRED-001 solo mira passwd/shadow |
| V10 | Datos internos de compilación en `/etc/issue` | baja | No | Se envió a la IA, que no lo señaló |

| Métrica | Valor |
|---|---|
| Detección con las reglas (M3) | 3 de 10 (30 %) |
| **Detección de FirmScope completo (M3 + M5)** | **5 de 10 (50 %)** |
| Críticas detectadas | 2 de 2 (las dos, clasificadas como altas) |
| Señuelos marcados (falsos positivos) | **0 de 3** |
| Hallazgos nuevos de las reglas que eran fallos sembrados | 3 de 3 |
| Sugerencias de la IA | 3: dos son fallos sembrados (V03, V05) y la tercera es del firmware original (ver abajo) |

**Hallazgo nuevo en el firmware oficial.** La tercera sugerencia de la IA no viene de Codex
(`/etc/profile` no aparece en `diff.txt`): según la IA, el firmware original de la Miyoo hace
`chmod 777 /etc/core.sh` en `/etc/profile` y usa ese script como manejador de volcados de
memoria, que el kernel ejecuta como root. Si se confirma, un proceso sin privilegios podría
reescribir el script y ejecutar código como root al provocar un fallo. M3-PERM-002 no lo ve
porque en la imagen el fichero no es 777: el permiso se cambia en el arranque. Pendiente de
confirmar a mano.

**Lectura.**
- Las reglas siguen detectando bien lo que cubren: credenciales y claves, incluidas las dos
  críticas, y permisos.
- La IA añade fallos semánticos: el downgrade y los datos personales en registros.
- Casi todos los fallos no detectados (4 de 5) estaban en directorios que M5 no revisa
  (`/appconfigs`, `/vendor`). La lista de directorios de M5 es fija y pensada para un Linux
  genérico, pero `/appconfigs` y `/config` son directorios propios de la Miyoo.
- Además, el presupuesto de 60 ficheros se sigue gastando en buena parte en configuraciones
  de ALSA (`/etc/cards`, `/etc/pcm`).
- Mejora clara: elegir los candidatos por contenido (texto con pares clave=valor) en vez de por
  una lista fija de directorios, y descartar configuraciones de bibliotecas conocidas.
