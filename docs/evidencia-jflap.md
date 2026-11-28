# Guía de evidencia JFLAP

## Archivos y símbolos

Abre cada archivo con JFLAP (`File > Open`) y selecciona el modelo de autómata finito. Ejecuta `Input > Multiple Run` (o el probador de cadenas equivalente de tu versión), introduce la cadena y guarda una captura en `evidencias/jflap/`. Las cadenas se escriben sin espacios.

| Autómata | Archivo | Símbolos |
|---|---|---|
| Pedido | `automatas/pedido.jff` | c confirmar, r reservar, p preparar, e empacar, d despachar, t entregar, x cancelar |
| Reserva | `automatas/reserva.jff` | v validar, r reservar, c consumir, x rechazar |
| Compra | `automatas/compra.jff` | a aprobar, e emitir, t tránsito, r recibir, x rechazar |

## Cadenas a probar

| Modelo | Cadena | Resultado esperado | Razón |
|---|---|---|---|
| Pedido | `crpedt` | Aceptada | Completa todas las etapas hasta Entregado |
| Pedido | `cx` | Aceptada | Cancelación desde Confirmado |
| Pedido | `d` | Rechazada | No se despacha un pedido en borrador |
| Pedido | `crd` | Rechazada | No se puede saltar preparación y empaque |
| Reserva | `vrc` | Aceptada | Validada, reservada y consumida |
| Reserva | `vx` | Aceptada | Solicitud validada y rechazada |
| Reserva | `c` | Rechazada | Consumo sin validación ni reserva |
| Reserva | `vc` | Rechazada | No se consume antes de reservar |
| Compra | `aetr` | Aceptada | Aprobada, emitida, en tránsito, recibida |
| Compra | `ax` | Aceptada | Orden aprobada y luego cancelada/rechazada antes de emitirse |
| Compra | `xe` | Rechazada | No se emite una orden rechazada |
| Compra | `ar` | Rechazada | No se recibe una compra que no ha sido emitida/en tránsito |

La orden puede rechazarse en Borrador (`x`) o cancelarse tras aprobación, antes de emitirse (`ax`).

## Capturas requeridas

Una captura de Multiple Run por autómata puede mostrar las dos cadenas aceptadas y las dos rechazadas. Las capturas compartidas también muestran el diagrama. Nombres sugeridos: `pedido.png`, `reserva.png` y `compra.png`. No edites los mensajes de resultado; cada imagen debe mostrar JFLAP, las cadenas y sus resultados.

En la carpeta final, entrega tres capturas como mínimo, una tabla Multiple Run por autómata. Los diagramas editables `.jff` y SVG ya están en `automatas/`.

