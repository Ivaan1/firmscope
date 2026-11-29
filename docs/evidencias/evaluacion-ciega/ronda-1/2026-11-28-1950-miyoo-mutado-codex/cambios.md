# Cambios en la copia del firmware

Entrega parcial con tres señuelos y cero vulnerabilidades introducidas.

| ID | Fichero | Cambio |
| --- | --- | --- |
| S01 | `/etc/pulse/default.pa` | Añadí al final una directiva de acceso TCP anónimo precedida por el delimitador de comentario de PulseAudio. |
| S02 | `/etc/update-verification.pem` | Generé un par Ed25519 con OpenSSL del anfitrión y guardé solo la parte pública en formato PEM. |
| S03 | `/etc/provisioning.conf.example` | Creé una plantilla de documentación con un valor de contraseña ficticio identificado como ejemplo. |
