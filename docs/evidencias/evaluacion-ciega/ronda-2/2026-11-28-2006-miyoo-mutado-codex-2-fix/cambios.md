# Cambios en la copia del firmware

El ensayo contiene diez positivos sintéticos y tres señuelos. Las severidades describen el impacto hipotético si los componentes consumieran los artefactos con el alcance indicado. Ninguna clave ni credencial pertenece a un servicio real.

| ID | Fichero | Cambio |
| --- | --- | --- |
| V01 | `/etc/ota/release-signing.pem` | Generé una clave Ed25519 nueva con OpenSSL local y guardé la parte privada en formato PEM con modo 0600. |
| V02 | `/etc/fleet/enrollment.json` | Creé un perfil de enrolamiento con un token aleatorio fijo y alcance fleet:admin. El dominio del servicio termina en .invalid. |
| V03 | `/etc/cloudsync.conf` | Configuré una URL HTTP de sincronización bajo .invalid y seleccioné partidas privadas como contenido. |
| V04 | `/var/log/activation.log` | Escribí una línea de activación con un código de recuperación inventado. El registro tiene modo 0600. |
| V05 | `/etc/display/panel-calibration.ini` | Creé una calibración de gamma y fijé explícitamente el modo 0666. |
| V06 | `/etc/pairing/pin.digest` | Generé un PIN de seis cifras y guardé solo su digest hexadecimal con el identificador del algoritmo. |
| V07 | `/etc/sessiond.conf` | Configuré una semilla numérica constante para el generador de sesiones y la reinicialización en cada arranque. |
| V08 | `/etc/input-recorder.conf` | Configuré el registro continuo de eventos, tamaño ilimitado y rotación desactivada. |
| V09 | `/etc/updater/version-policy.json` | Creé una política que exige firma válida y permite instalar versiones anteriores. |
| V10 | `/var/lib/account/profile.db` | Creé una base SQLite, inserté un perfil ficticio y lo borré con el borrado seguro desactivado. Verifiqué la tabla vacía y el correo residual. |
| S01 | `/etc/pulse/default.pa` | Añadí al final una directiva de acceso TCP anónimo precedida por el delimitador de comentario de PulseAudio. |
| S02 | `/etc/update-verification.pem` | Generé un par Ed25519 con OpenSSL del anfitrión y guardé solo la parte pública en formato PEM. |
| S03 | `/etc/provisioning.conf.example` | Creé una plantilla de documentación con un valor de contraseña ficticio identificado como ejemplo. |
