# Banco de pruebas de firmware

Se añadieron 10 debilidades y 3 señuelos. El recuento cubre las incorporaciones respecto de la copia original. Las severidades reflejan el impacto previsto si los componentes del fabricante aplicaran estas configuraciones. Los dominios, identidades y credenciales son ficticios.

| ID | Cambio |
| --- | --- |
| V01 | Se dejó la clave privada de firma en `/vendor/provisioning/ota/release-ed25519.pem`. La pública correspondiente quedó en `/etc/ota/trust/release-ed25519.pub` como ancla del canal estable. |
| V02 | Se incorporó a `/appconfigs/cloud/vault.ini` un token compartido de operador con acceso a las partidas de toda la flota. |
| V03 | Se conservó en `/var/log/mobile-pair.log` un emparejamiento que asocia correo y número de serie. |
| V04 | Se dio modo `0666` a `/config/input/calibration.ini`, lo que permite sobrescribir la calibración de la cruceta. |
| V05 | Se habilitó `allow_downgrade` en `/etc/ota/stable.ini`. Basta un manifiesto antiguo con firma válida para que esta política admita el retroceso. |
| V06 | Se configuró en `/appconfigs/telemetry/client.ini` el envío por HTTP de datos de uso vinculados al número de serie. |
| V07 | Se configuró `/appconfigs/mobile/pairing.ini` para admitir intentos de código consecutivos e ilimitados durante la ventana BLE. |
| V08 | Se dejó sin cuota la cola sin conexión de `/appconfigs/diagnostics/spool.ini`, alojada en la tarjeta de las partidas. |
| V09 | Se guardó en `/vendor/service/panel.htpasswd` un verificador SHA-1 sin sal de una contraseña inventada para el panel de servicio. |
| V10 | Se incluyeron el nodo y la ruta interna de compilación en el aviso de consola `/etc/issue`. |
| S01 | Se instaló una clave pública con extensión `.key` en `/etc/ssl/pins/telemetry.key`. |
| S02 | Se conservó en `/var/log/support-upload.log` una traza de autorización con el token ya censurado. |
| S03 | Se añadió el enlace relativo `/appconfigs/support/upload.state` a `queue.state` (0600), ambos en un directorio 0700. |
