# Matriz de trazabilidad de la entrega

| Requisito | Evidencia |
|---|---|
| Tres DFA con Q, Sigma, q0, F, delta | `automatas/*.jff`, `docs/informe.md` |
| Dos válidas y dos inválidas por autómata | `docs/informe.md`, `automatas/README.md` |
| Grafo ponderado y ruta AMR | `data/planta.json`, `scripts/run_demo.py` |
| Dijkstra/BFS y Big-O | `src/logistpulse/algoritmos.py`, `docs/pseudocodigo.md` |
| FEFO y reposición | `src/logistpulse/algoritmos.py`, `docs/pseudocodigo.md` |
| 3 P, 4 NP, 3 NP-completo | `docs/analisis-correos.md` |
| Certificado y verificador | `verify_vertex_cover`, tests de certificado |
| Casos normales, límite e inválidos | `tests/test_algoritmos.py` |
| Nota sobre parada | `docs/nota-parada.md` |
| Tres sprints y release | `docs/sprints.md`, historial Git y tag `v1.0.0` |
| Informe y presentación | `outputs/pdf/informe_logistpulse.pdf`, `outputs/pdf/presentacion_logistpulse.pdf` |

