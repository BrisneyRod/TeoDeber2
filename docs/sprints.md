# Gestión de tres sprints

| Sprint | Backlog y responsables | Evidencia de revisión | Resultado |
|---|---|---|---|
| 1 | Formalización: autómatas y grafo; coordinación y formalización | Tablas de transición, secuencias y supuestos del grafo | `.jff`, SVG y `planta.json` |
| 2 | Algoritmos: Dijkstra, FEFO, reposición y pruebas; algoritmos e implementación | Tests normales, límite e inválidos; revisión de Big-O | `algoritmos.py`, `test_algoritmos.py`, pseudocódigo |
| 3 | Complejidad, diez fichas, informe y exposición; análisis y comunicación | Matriz 3/4/3, revisión de certificados y retrospectiva | informe, release y presentación |

## Retrospectiva

Funcionó separar búsqueda de verificación: una solución puede ser difícil de encontrar pero fácil de comprobar. Debe mejorarse en futuras iteraciones la ejecución de pruebas de cadenas directamente desde JFLAP junto con una captura de la interfaz; por eso se dejan secuencias y archivos `.jff` legibles y reproducibles.

