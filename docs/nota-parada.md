# Decidibilidad, computabilidad y eficiencia

Decidibilidad pregunta si existe un algoritmo que termine para toda entrada válida y responda correctamente Sí o No. Computabilidad pregunta si la relación o función puede calcularse mediante un procedimiento efectivo en un modelo de cómputo; es una frontera de existencia, no una promesa de rapidez. Complejidad cuantifica los recursos que consume un procedimiento en función del tamaño de la entrada, medido en bits o en `V`, `E`, `L` y `P`.

Una instancia logística finita, por ejemplo una red con `n` centros, es decidible porque se puede enumerar cada ruta posible, evaluar su costo y terminar después de un número finito de candidatos. Esa estrategia puede costar `O(n!)` y ser impracticable, pero sigue siendo un decisor. Un algoritmo polinómico o una heurística cambia la utilidad práctica, no la existencia de una respuesta.

La pregunta general “¿este programa arbitrario termina para toda entrada?” es distinta: no fija un espacio finito de candidatos ni una cota que permita agotar la búsqueda. El problema de la parada demuestra que no existe un algoritmo general que decida correctamente para todos los programas y entradas si terminan. Por eso no debe confundirse “la búsqueda de esta instancia finita termina” con “todo programa posible termina”.

En LOGISTPULSE, Dijkstra, BFS, FEFO y reposición son computables y terminan bajo sus precondiciones; las búsquedas exactas de SAT/TSP/Vertex Cover también terminan en instancias finitas, pero su crecimiento puede hacer inviable el tamaño real. La separación evita llamar “no computable” a un algoritmo que solamente es costoso.

