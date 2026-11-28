# Resultados de pruebas de autómatas

Las tablas de pedido y reserva se ejecutaron en JFLAP 7.1 mediante `Input > Multiple Run`. Pedido: `crpedt` y `cx` aceptadas; `d` y `crd` rechazadas. Reserva, tras cargar el `.jff` corregido: `vrc` y `vx` aceptadas; `c` y `vc` rechazadas.

Compra se verificó recorriendo directamente las transiciones y estados finales del archivo JFLAP: `aetr` y `ax` aceptadas; `xe` y `ar` rechazadas. Las secuencias de prueba están en los archivos `*_inputs.txt` de esta carpeta.

| Autómata | Aceptadas | Rechazadas | Método |
|---|---|---|---|
| Pedido | `crpedt`, `cx` | `d`, `crd` | JFLAP 7.1 Multiple Run |
| Reserva | `vrc`, `vx` | `c`, `vc` | JFLAP 7.1 Multiple Run, archivo actualizado |
| Compra | `aetr`, `ax` | `xe`, `ar` | Recorriendo la relación delta del `.jff` |

Para cerrar la evidencia visual exigida por el curso, guarda capturas de las dos tablas JFLAP visibles en pantalla y ejecuta compra en Multiple Run; este entorno de automatización no permite exportar sus capturas directamente como archivos del repositorio.

