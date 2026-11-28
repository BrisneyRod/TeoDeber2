# Resultados de pruebas de autómatas

Las tres tablas se ejecutaron en JFLAP 7.1 mediante `Input > Multiple Run`. Pedido: `crpedt` y `cx` aceptadas; `d` y `crd` rechazadas. Reserva, tras cargar el `.jff` corregido: `vrc` y `vx` aceptadas; `c` y `vc` rechazadas. Compra: `aetr` y `ax` aceptadas; `xe` y `ar` rechazadas.

Las secuencias de prueba están en los archivos `*_inputs.txt` de esta carpeta.

| Autómata | Aceptadas | Rechazadas | Método |
|---|---|---|---|
| Pedido | `crpedt`, `cx` | `d`, `crd` | JFLAP 7.1 Multiple Run |
| Reserva | `vrc`, `vx` | `c`, `vc` | JFLAP 7.1 Multiple Run, archivo actualizado |
| Compra | `aetr`, `ax` | `xe`, `ar` | JFLAP 7.1 Multiple Run |

Las capturas originales de las tablas ejecutadas en JFLAP 7.1 están en `capturas/`: `pedido-multiple-run.png`, `reserva-multiple-run.png` y `compra-multiple-run.png`. Cada imagen muestra el diagrama y los cuatro resultados de Multiple Run.

