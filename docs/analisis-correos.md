# Fichas de los diez correos del simulador

## Tabla resumen

| ID | Problema de decisión | Clase/evidencia | Algoritmo | Complejidad temporal | Espacio | Estrategia |
|---|---|---|---|---|---|---|
| P1 | ¿Existe camino Durán–Norte? | P: BFS | BFS | O(V+E) | O(V) | exacta |
| P2 | ¿Cuál es el menor tiempo? | P: Dijkstra, pesos no negativos | Dijkstra | O((V+E) log V) | O(V+E) | exacta |
| P3 | ¿Cuál es el flujo máximo? | P: Edmonds–Karp | Edmonds–Karp | O(VE²) | O(V+E) | exacta |
| N1 | ¿Son isomorfos dos grafos? | NP: permutación verificable | enumeración | O(n! n²) | O(n²) | exacta, pequeña |
| N2 | ¿Existe divisor d≤B? | NP: d como certificado | prueba por división | O(B·M(log N)) | O(1) | exacta |
| N3 | ¿Existe x≤B con gˣ=h mod p? | NP: x como certificado | búsqueda modular | O(B log B M(log p)) | O(log p) | exacta, acotada |
| N4 | ¿Hay automorfismo no trivial? | NP: permutación | permutaciones | O(n! n²) | O(n²) | exacta, pequeña |
| C1 | ¿Es satisfacible una 3-CNF? | NP-completo; Cook–Levin | DPLL/backtracking | O(2ⁿm) peor caso | O(n+m) | exacta, pequeña |
| C2 | ¿Existe tour ≤L? | NP-completo; Hamiltonian Cycle | permutaciones | O(n! n) | O(n) | exacta, pequeña |
| C3 | ¿Hay Vertex Cover de tamaño ≤k? | NP-completo; CLIQUE/complemento | subconjuntos | O(2ⁿ(V+E)) | O(V+E) | exacta, pequeña |

En todos los casos se analiza la versión de decisión cuando se declara una clase. “NP” aquí significa que se exhibe un certificado con verificación polinómica; no significa NP-completo ni que se haya probado `P != NP`.

## Fichas

### P1 — Pedidos alcanzables desde la planta

**Entrada y salida.** Grafo dirigido de rutas activas, origen Durán y destino Norte; salida Sí/No. **Evidencia.** BFS marca cada vértice una vez, termina al alcanzar el destino o agotar la cola y entrega un decisor exacto. La implementación equivalente está en `algoritmos.py` (`bfs_path`). Tiempo `O(V+E)`, espacio `O(V)`. Pruebas: camino disponible y destino aislado.

### P2 — Ruta de menor tiempo

**Entrada y salida.** Grafo con pesos de viaje no negativos, origen Quito y destino Guayaquil; devuelve costo y ruta. **Evidencia.** Dijkstra es exacto bajo la precondición de pesos no negativos; termina porque la cola contiene finitamente los vértices y relajaciones. Tiempo `O((V+E) log V)`, espacio `O(V+E)`. Pruebas: ruta directa contra ruta con intermediarios y nodo inalcanzable.

### P3 — Capacidad máxima de despacho

**Entrada y salida.** Red dirigida con capacidades, fuente Planta y sumidero Clientes; devuelve el máximo flujo. **Evidencia.** Edmonds–Karp usa BFS en la red residual y termina; el teorema max-flow/min-cut justifica exactitud. Tiempo `O(VE²)`, espacio `O(V+E)`. Es P porque la salida puede convertirse en la pregunta “¿flujo ≥K?”. Pruebas: cuello de botella, capacidades cero y red sin camino.

### N1 — Isomorfismo entre dos redes

**Entrada y salida.** Dos grafos de `n` vértices; Sí si existe una biyección que preserve adyacencia. **Certificado.** Una permutación `π`; el verificador comprueba `A[i,j]=B[π(i),π(j)]` para todos los pares en `O(n²)`. La búsqueda exhaustiva es decidible y exacta, pero `O(n!n²)`. No se afirma NP-completitud: el problema general de isomorfismo de grafos tiene evidencia de pertenencia a NP y no se necesita resolver su estatus fino para este deber.

### N2 — Divisor en un intervalo

**Entrada y salida.** `N,B` binarios; Sí si existe `2≤d≤B` que divide a `N`. **Certificado.** `d`, con longitud polinómica en la entrada; verificar rango y `N mod d=0` es polinómico en el número de bits. Buscar por división cuesta `O(B·M(log N))`, que puede ser exponencial en `log B`; espacio O(1) aparte de enteros. Es decidible y computable; la etiqueta NP solo usa el verificador, no una afirmación de NP-completitud.

### N3 — Logaritmo discreto acotado

**Entrada y salida.** `p,g,h,B`; Sí si `0≤x≤B` y `gˣ mod p=h`. **Certificado.** `x`; exponenciación modular rápida verifica la respuesta en tiempo polinómico en los bits de `p` y `B`. La búsqueda iterativa es exacta y decidible, `O(B log B M(log p))`, espacio O(log p). Al ser una cota explícita, no se extrapola la búsqueda a una afirmación de dificultad general.

### N4 — Automorfismo no trivial

**Entrada y salida.** Grafo `G`; Sí si una permutación distinta de identidad preserva adyacencias. **Certificado.** La permutación; verificación O(n²). Enumerar permutaciones cuesta `O(n!n²)` y termina. Es una demostración de pertenencia a NP, no de NP-completitud.

### C1 — Restricciones de asignación (3-SAT)

**Entrada y salida.** Fórmula 3-CNF con `n` variables y `m` cláusulas; Sí si existe asignación satisfactoria. **Certificado/verificador.** Una asignación se verifica recorriendo las cláusulas en O(n+m). **Dureza.** SAT es NP-completo por Cook–Levin; 3-SAT conserva NP-completitud mediante la transformación polinómica de cláusulas a tamaño tres. Backtracking/DPLL es exacto, decidible y tiene peor caso `O(2ⁿm)`.

### C2 — Recorrido de todos los centros (TSP decisión)

**Entrada y salida.** Matriz de distancias y límite `L`; Sí si existe tour que parte y regresa al origen, visita cada centro una vez y cuesta ≤L. **Certificado/verificador.** Una permutación de centros se verifica sumando `n` distancias en O(n). **Dureza.** Hamiltonian Cycle se reduce polinómicamente a TSP decisión asignando peso 1 a aristas del grafo y peso 2 a no aristas, con límite `n`. La enumeración es exacta y `O(n!n)`.

### C3 — Cobertura de corredores (Vertex Cover)

**Entrada y salida.** Grafo de zonas y `k`; Sí si un conjunto de hasta `k` vértices cubre todas las aristas. **Certificado/verificador.** El conjunto elegido; se comprueba tamaño y cada arista en O(V+E). **Dureza.** `CLIQUE` se reduce a Vertex Cover mediante `S` es clique en `G` si y solo si `V\S` es vertex cover en el complemento; la transformación es polinómica. Enumerar subconjuntos es exacto, `O(2ⁿ(V+E))`; para instancias grandes se justificaría una heurística separada, nunca como prueba exacta.

