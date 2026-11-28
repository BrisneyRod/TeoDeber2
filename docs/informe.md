# Informe técnico de LOGISTPULSE

## Alcance y supuestos

Se modelan tres procesos como autómatas finitos deterministas con función de transición parcial: un evento sin transición definida rechaza la cadena. La planta se representa como grafo no dirigido con pesos no negativos y se analizan dos reglas de inventario. El grafo de demostración usa `R` como origen y `D` como destino; la ruta AMR busca distancia mínima.

## Autómatas

Cada modelo se expresa como `M=(Q,Σ,q0,F,δ)`. Los eventos y archivos JFLAP están en `automatas/`.

**Pedido.** `Q={Borrador,Confirmado,Reservado,Preparación,Empacado,Despachado,Entregado,Cancelado}`, `Σ={c,r,p,e,d,t,x}`, `q0=Borrador`, `F={Entregado,Cancelado}`. La función `δ` contiene `Borrador-c→Confirmado`, `Confirmado-r→Reservado`, `Confirmado-x→Cancelado`, `Reservado-p→Preparación`, `Preparación-e→Empacado`, `Empacado-d→Despachado`, `Despachado-t→Entregado`. Ejemplos válidos: `crpedt` y `cx`; inválidos: `d` y `crd`.

**Reserva.** `Q={Solicitada,Validada,Reservada,Consumida,Rechazada}`, `Σ={v,r,c,x}`, `q0=Solicitada`, `F={Consumida,Rechazada}`. `δ` contiene `Solicitada-v→Validada`, `Solicitada-x→Rechazada`, `Validada-r→Reservada`, `Validada-x→Rechazada`, `Reservada-c→Consumida`. Válidos: `vrc` y `vx`; inválidos: `c` y `vc`.

**Orden de compra.** `Q={Borrador,Aprobada,Emitida,En tránsito,Recibida,Rechazada}`, `Σ={a,e,t,r,x}`, `q0=Borrador`, `F={Recibida,Rechazada}`. `δ` contiene `Borrador-a→Aprobada`, `Borrador-x→Rechazada`, `Aprobada-x→Rechazada`, `Aprobada-e→Emitida`, `Emitida-t→En tránsito`, `En tránsito-r→Recibida`. Válidos: `aetr` y `ax`; inválidos: `xe` y `ar`.

En JFLAP, cada secuencia anterior se prueba como una cadena de símbolos documentada en `automatas/README.md`; se conserva el resultado aceptada/rechazada como evidencia de transición.

## Planta y ruta

La planta es un grafo no dirigido `G=(V,E,w)`, con `V={R,B,C,A,P,E,D}` y pesos en metros. Dijkstra devuelve `R→B→A→P→E→D` con costo `2+2+1+2+4=11`. No hay pesos negativos, así que se cumple la precondición. La implementación conserva predecesores para reconstruir la ruta y rechaza entradas mal formadas.

## Inventario

FEFO filtra vencidos y lotes sin disponibilidad, ordena por vencimiento y desempata por código. Con `L-01` y `L-02` venciendo el mismo día, `L-01` se consume primero. La reposición calcula `posición=disponible+en_orden-reservado`; para `18+10-5=23`, mínimo 30 y objetivo 50, sugiere 27. Las pruebas cubren demanda cero, faltante, vencimiento, empate, frontera `posición=mínimo` y datos inválidos.

## Complejidad y límites

La tabla y las fichas completas están en `analisis-correos.md`. La clasificación sigue la evidencia del simulador: P para BFS, Dijkstra y flujo máximo; NP para isomorfismo, factor en rango, logaritmo discreto acotado y automorfismo; NP-completo para 3-SAT, TSP de decisión y Vertex Cover. En los cuatro casos NP se prueba pertenencia mediante certificado y verificador, sin afirmar que no estén en P.

Todos los problemas finitos descritos son decidibles y computables: una búsqueda exhaustiva termina, aunque pueda ser factorial o exponencial. Esto no implica utilidad práctica para entradas grandes. El contraste con el problema de la parada se explica en `nota-parada.md`: allí se pregunta por programas arbitrarios y no existe un decisor general.

