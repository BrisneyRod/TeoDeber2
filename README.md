# LOGISTPULSE - Deber 2 de Teoría de la Computación

Entrega reproducible sobre autómatas, rutas, inventario y complejidad.

## Contenido

- `automatas/`: tres modelos JFLAP `.jff` y sus diagramas SVG.
- `data/planta.json`: grafo ponderado y escenario AMR.
- `src/logistpulse/algoritmos.py`: Dijkstra, BFS, FEFO, reposición y verificador Vertex Cover.
- `src/logistpulse/casos.py`: resolutores y verificadores para los diez correos.
- `tests/`: pruebas centrales y de los diez casos.
- `docs/analisis-correos.md`: tabla y fichas técnicas.
- `docs/evidencia-jflap.md`: cadenas y guía para JFLAP.
- `docs/nota-parada.md`: decidibilidad, computabilidad y problema de la parada.
- `outputs/pdf/`: informe y presentación.

## Ejecución

Requiere Python 3.10 o posterior y no usa dependencias externas para el código de algoritmos.

```bash
python -m unittest discover -s tests -v
python scripts/run_demo.py
```

La demo calcula la ruta `R -> B -> A -> P -> E -> D` de costo 11, una reserva FEFO, una sugerencia de reposición de 27 y las respuestas del verificador de certificados.

## JFLAP

Abre los `.jff` desde la carpeta `automatas/`. Las entradas de prueba están en `evidencias/jflap/*_inputs.txt`; la guía explica resultados esperados y capturas requeridas. Las imágenes de las capturas deben guardarse en esa misma carpeta antes de enviar el paquete final.

## Versionado

El historial documenta tres sprints. La versión corregida y final se identifica con la etiqueta `v1.0.1`.
