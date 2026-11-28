# LOGISTPULSE — Deber 2 de Teoría de la Computación

Entrega reproducible para modelar procesos logísticos, analizar rutas e inventario y relacionar diez casos operativos con decidibilidad, computabilidad y complejidad.

## Contenido

- `automatas/`: tres autómatas finitos deterministas en formato JFLAP (`.jff`) y diagramas SVG.
- `data/planta.json`: grafo ponderado de la planta y escenario de prueba.
- `src/logistpulse/algoritmos.py`: Dijkstra, BFS, FEFO, reposición y verificador de Vertex Cover.
- `tests/`: pruebas normales, límite e inválidas.
- `docs/informe.md`: informe técnico principal.
- `docs/analisis-correos.md`: tabla resumen y diez fichas del simulador.
- `docs/pseudocodigo.md`: pseudocódigo, terminación y Big-O.
- `docs/nota-parada.md`: nota de una página sobre decidibilidad, computabilidad y el problema de la parada.
- `docs/sprints.md`: backlog, tres sprints, revisiones y retrospectiva.
- `docs/presentacion.md`: guion de exposición de 8–10 minutos.
- `scripts/run_demo.py`: ejecución reproducible que produce `outputs/demo.json`.

## Ejecución

Requiere Python 3.10+ y no necesita dependencias externas:

```bash
python -m unittest discover -s tests -v
python scripts/run_demo.py
```

La salida esperada de la demo incluye la ruta `R -> B -> A -> P -> E -> D`, costo 11, una reserva FEFO completa, una sugerencia de reposición de 27 unidades y verificaciones `True/False` para certificados válidos e inválidos.

## Revisión de autómatas

Cada `.jff` puede abrirse en JFLAP como un DFA. Los símbolos están documentados en `automatas/README.md`; `docs/informe.md` incluye las secuencias válidas e inválidas y el motivo de cada resultado.

## Versionado

La entrega está organizada en tres sprints y debe cerrarse con la etiqueta `v1.0.0`.


- `src/logistpulse/casos.py`: resolutores y verificadores de los diez correos.
- `docs/evidencia-jflap.md`: secuencias esperadas y gu�a para capturas reales de JFLAP.

