# Pseudocódigo y análisis

## Dijkstra

```text
DIJKSTRA(G, s, t)
  para cada v en V: dist[v] <- infinito; previo[v] <- NIL
  dist[s] <- 0; Q <- {(0,s)}
  mientras Q no esté vacía:
    (du,u) <- extraer_mínimo(Q)
    si du != dist[u]: continuar
    para cada (u,v,w) en E saliente:
      si w < 0: error (precondición incumplida)
      si dist[u] + w < dist[v]:
        dist[v] <- dist[u] + w; previo[v] <- u; insertar(Q,(dist[v],v))
  reconstruir t siguiendo previo; si dist[t] = infinito, no existe ruta
```

El ciclo procesa una cola finita y cada relajación mejora una distancia; por ello termina. Con lista de adyacencia y heap: tiempo `O((|V|+|E|) log |V|)`, espacio `O(|V|+|E|)`. Si no hay pesos, BFS obtiene el menor número de aristas en `O(|V|+|E|)`.

## FEFO

```text
FEFO(lotes, demanda, hoy)
  candidatos <- {l | l.vencimiento >= hoy y l.disponible > 0}
  ordenar candidatos por (vencimiento ascendente, código ascendente)
  pendiente <- demanda; plan <- []
  para lote en candidatos:
    tomar <- min(pendiente, lote.disponible)
    agregar (lote.código, tomar) a plan; pendiente <- pendiente - tomar
    si pendiente = 0: devolver plan completa
  devolver plan parcial y stock insuficiente
```

La lista finita se ordena y el recorrido avanza; termina. Con `L` lotes, tiempo `O(L log L)` y espacio `O(L)` incluyendo candidatos y salida. La política elegida es reserva parcial informada: nunca usa lote vencido y reporta el faltante para reposición o espera.

## Reposición

```text
REPOSICION(productos)
  para cada SKU:
    posición <- disponible + en_orden - reservado
    si posición <= mínimo: sugerencia <- max(0, objetivo - posición)
    si no: sugerencia <- 0
    emitir (SKU, posición, sugerencia)
```

El recorrido tiene `P` iteraciones y siempre avanza, por tanto termina. Tiempo `O(P)` y espacio auxiliar `O(1)`, u `O(P)` si se conserva la lista de sugerencias. Incluir órdenes abiertas en `posición` evita duplicar compras.

