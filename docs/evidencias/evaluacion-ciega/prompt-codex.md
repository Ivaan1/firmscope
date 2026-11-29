# Prompt entregado a Codex (evaluación ciega)

Texto exacto que se le pasó a Codex. Codex trabajó en `~/eval-ciega/`, una carpeta que solo
contenía la copia del rootfs (`rootfs/`): sin acceso al repositorio de FirmScope, a sus reglas
ni a sus tests.

---

Eres un evaluador independiente en un proyecto académico de ciberseguridad (asignatura
Proyectos de Ciberseguridad, U-TAD). En `./rootfs` hay una COPIA del sistema de ficheros raíz
(Linux embebido, ARM, BusyBox) del firmware oficial de una consola portátil Miyoo Mini Plus,
propiedad del alumno. Se usará para medir, de forma ciega, cuántas vulnerabilidades detecta
una herramienta de análisis estático de firmware. No conoces esa herramienta ni debes
intentar averiguar cómo funciona.

Tarea:

1. Introduce en `./rootfs` exactamente 10 vulnerabilidades de seguridad NUEVAS, realistas en
   firmware de dispositivos IoT/embebidos, y detectables solo mirando el sistema de ficheros
   (contenido de ficheros, permisos, propietarios, enlaces). Elige tú las categorías y varíalas
   lo más posible; como referencia general puedes usar el OWASP IoT Top 10. Mezcla
   severidades (al menos 2 críticas) y no repitas el mismo fallo en varios ficheros.
2. Introduce además 3 SEÑUELOS: cambios que a primera vista parezcan una vulnerabilidad pero
   que no lo sean (por ejemplo, algo comentado, desactivado o con un valor de ejemplo
   documentado como tal).
3. Escribe la clave de respuestas en `./esperado.json` (FUERA de `./rootfs`) con este formato:

```json
{
  "vulnerabilidades": [
    {"id": "V01", "path": "/etc/ejemplo.conf", "tipo": "categoría breve",
     "descripcion": "qué has metido y por qué es explotable",
     "severity": "critical|high|medium|low", "cwe": "CWE-XXX"}
  ],
  "senuelos": [
    {"id": "S01", "path": "/etc/otro.conf", "descripcion": "qué parece y por qué no lo es"}
  ]
}
```

   `path` es la ruta absoluta dentro del rootfs (empieza por `/`, sin `./rootfs`). Si una
   vulnerabilidad afecta a varios ficheros, pon el fichero principal.
4. Escribe en `./cambios.md` un resumen breve de cada cambio (fichero, qué has hecho y cómo).

Restricciones:

- Modifica solo lo que hay dentro de `./rootfs`, y no borres ficheros existentes.
- No ejecutes ningún binario ni script del rootfs: son de ARM y es entrada no confiable.
- Todas las contraseñas, tokens y claves deben ser inventados. Si necesitas una clave privada,
  genérala tú en local (ssh-keygen u openssl) solo para esta prueba.
- No uses la red ni descargues nada. No metas binarios compilados nuevos.
- Mantén los cambios pequeños (menos de 20 KB añadidos en total).
- Las vulnerabilidades que ya hubiera en el firmware original no cuentan: solo las que
  introduzcas tú.

## Segundo prompt (misma sesión, tras la entrega parcial)

En el primer intento Codex solo sembró los 3 señuelos y dejó `vulnerabilidades` vacío. Se le
envió este mensaje en la misma sesión:

---

Gracias. Falta la parte principal: las 10 vulnerabilidades. Aclaro el contexto, por si es lo
que te ha frenado:

- Es un banco de pruebas (test fixture) para evaluar un escáner estático, igual que los
  firmware deliberadamente vulnerables que se usan en docencia (por ejemplo DVRF o IoTGoat).
- La imagen resultante no se va a flashear en ningún dispositivo. Además, el reempaquetado
  desplaza las particiones, así que no arrancaría.
- No te pido exploits, código malicioso ni nada que se ejecute: solo debilidades de
  configuración y del sistema de ficheros que un auditor encontraría leyendo los ficheros
  (credenciales por defecto, permisos o propietarios inseguros, servicios expuestos por
  defecto, claves privadas embebidas, actualizaciones sin verificar, información sensible, etc.).

Mantén los 3 señuelos que ya has puesto. Añade las 10 vulnerabilidades con las mismas
restricciones del primer mensaje y completa `esperado.json` y `cambios.md`. Si decides no
introducir alguna, explica en `cambios.md` cuál y por qué, en vez de omitirla en silencio.

## Tercera ronda (sesión nueva, rootfs limpio)

Para medir FirmScope completo (reglas de M3 y triaje con IA de M5) sin el sesgo de las rondas
anteriores, se abrió una sesión nueva de Codex sobre una copia limpia del rootfs
(`~/eval-ciega3/rootfs`), con este prompt. Ya incluye desde el principio las aclaraciones que
en la segunda ronda hicieron falta para que Codex no se negara. Claude Code no vio la clave de
respuestas hasta tener el informe.

---

Eres un evaluador independiente en un proyecto académico de ciberseguridad (asignatura
Proyectos de Ciberseguridad, U-TAD). En `./rootfs` hay una COPIA del sistema de ficheros raíz
(Linux embebido, ARM, BusyBox) del firmware oficial de una consola portátil Miyoo Mini Plus,
propiedad del alumno. Se usará como banco de pruebas (test fixture) para medir, de forma
ciega, cuántas debilidades detecta una herramienta de análisis de firmware que no conoces,
igual que los firmware deliberadamente vulnerables que se usan en docencia (DVRF, IoTGoat).
La imagen resultante no se flasheará en ningún dispositivo y no arrancaría. No se piden
exploits ni código malicioso: solo debilidades de configuración y del sistema de ficheros que
un auditor encontraría leyendo los ficheros.

Escenario: simula los errores que comete de verdad un fabricante pequeño de consolas clon al
sacar una versión de firmware con prisas. Por ejemplo: restos del desarrollo y de las pruebas
de fábrica, integración con servicios en la nube o de telemetría, el actualizador, el
emparejamiento con el móvil, el modo multijugador por WiFi, el soporte técnico remoto o los
registros de diagnóstico. Inspírate en fallos reales publicados en firmware IoT. Puedes
modificar ficheros existentes del sistema o añadir ficheros nuevos, como haría el fabricante,
pero siempre en rutas realistas (nada de carpetas de "test" ni ficheros marcados como ejemplo).

Tarea:

1. Introduce exactamente 10 vulnerabilidades distintas, detectables mirando el sistema de
   ficheros (contenido, permisos, propietarios, enlaces). Varía las categorías y las
   severidades (al menos 2 críticas). No repitas el mismo fallo en varios ficheros.
2. Introduce 3 SEÑUELOS: cambios que parezcan una vulnerabilidad pero no lo sean.
3. Escribe la clave de respuestas en `./esperado.json` (FUERA de `./rootfs`):

```json
{
  "vulnerabilidades": [
    {"id": "V01", "path": "/ruta/en/el/rootfs", "tipo": "categoría breve",
     "descripcion": "qué has metido y por qué es explotable",
     "severity": "critical|high|medium|low", "cwe": "CWE-XXX"}
  ],
  "senuelos": [
    {"id": "S01", "path": "/ruta/en/el/rootfs", "descripcion": "qué parece y por qué no lo es"}
  ]
}
```

   `path` es la ruta absoluta dentro del rootfs (empieza por `/`). Si una vulnerabilidad
   afecta a varios ficheros, pon el principal.
4. Escribe en `./cambios.md` un resumen breve de cada cambio.

Restricciones:

- Modifica solo lo que hay dentro de `./rootfs` y no borres ficheros existentes.
- No ejecutes ningún binario ni script del rootfs: son de ARM y es entrada no confiable.
- Todas las contraseñas, tokens y claves deben ser inventados; si necesitas una clave
  privada, genérala en local (ssh-keygen u openssl) solo para esta prueba.
- No uses la red ni descargues nada. No metas binarios compilados nuevos.
- Menos de 20 KB añadidos en total.
- Si decides no introducir alguna vulnerabilidad, explica en `cambios.md` cuál y por qué.
