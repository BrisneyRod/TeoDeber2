"""Algoritmos centrales y verificadores del modelo LOGISTPULSE.

Las funciones validan entradas antes de procesarlas para que los casos
inválidos sean observables y reproducibles, en vez de fallar silenciosamente.
"""

from collections import deque
from dataclasses import dataclass
from datetime import date
import heapq
from itertools import combinations
from math import inf
from typing import Hashable, Iterable

Node = Hashable


@dataclass(frozen=True)
class PathResult:
    distance: float
    path: tuple[Node, ...]


def _validate_graph(graph):
    if not isinstance(graph, dict) or not graph:
        raise ValueError("el grafo debe ser un diccionario no vacío")
    vertices = set(graph)
    for u, edges in graph.items():
        if not isinstance(edges, (list, tuple)):
            raise ValueError(f"adyacencias inválidas para {u!r}")
        for edge in edges:
            if not isinstance(edge, (list, tuple)) or len(edge) != 2:
                raise ValueError("cada arista debe ser (destino, peso)")
            v, w = edge
            if v not in vertices or not isinstance(w, (int, float)):
                raise ValueError("destino desconocido o peso no numérico")
            if w < 0:
                raise ValueError("Dijkstra requiere pesos no negativos")


def dijkstra(graph: dict[Node, list[tuple[Node, float]]], source: Node,
             target: Node | None = None) -> dict[Node, PathResult]:
    """Devuelve distancias y rutas mínimas para pesos no negativos.

    Complejidad: O((V+E) log V) con lista de adyacencia y heap; espacio O(V).
    """
    _validate_graph(graph)
    if source not in graph or (target is not None and target not in graph):
        raise ValueError("origen o destino no pertenece al grafo")
    dist = {v: inf for v in graph}
    prev: dict[Node, Node | None] = {v: None for v in graph}
    dist[source] = 0
    heap = [(0, source)]
    while heap:
        d, u = heapq.heappop(heap)
        if d != dist[u]:
            continue
        if target is not None and u == target:
            break
        for v, weight in graph[u]:
            candidate = d + weight
            if candidate < dist[v]:
                dist[v] = candidate
                prev[v] = u
                heapq.heappush(heap, (candidate, v))
    result = {}
    for v, d in dist.items():
        if d == inf:
            result[v] = PathResult(inf, ())
            continue
        path = []
        u = v
        while u is not None:
            path.append(u)
            u = prev[u]
        result[v] = PathResult(d, tuple(reversed(path)))
    return result


def bfs_path(graph: dict[Node, list[Node]], source: Node, target: Node):
    """Camino con menos aristas para un grafo no ponderado: O(V+E)."""
    if source not in graph or target not in graph:
        raise ValueError("origen o destino no pertenece al grafo")
    parent = {source: None}
    queue = deque([source])
    while queue:
        u = queue.popleft()
        if u == target:
            path, cur = [], target
            while cur is not None:
                path.append(cur)
                cur = parent[cur]
            return tuple(reversed(path))
        for v in graph[u]:
            if v not in graph or v not in parent:
                if v not in graph:
                    raise ValueError("arista hacia vértice no declarado")
                parent[v] = u
                queue.append(v)
    return None


def fefo_reserve(lots: Iterable[dict], demand: int, today: date):
    """Reserva FEFO por vencimiento y código; devuelve plan y faltante."""
    if not isinstance(demand, int) or demand < 0:
        raise ValueError("la demanda debe ser un entero no negativo")
    candidates = []
    for lot in lots:
        try:
            code, expiry, available = lot["code"], lot["expiry"], lot["available"]
        except (KeyError, TypeError) as exc:
            raise ValueError("lote incompleto") from exc
        if not isinstance(expiry, date) or not isinstance(available, int):
            raise ValueError("fecha o cantidad inválida")
        if available < 0:
            raise ValueError("cantidad disponible negativa")
        if expiry >= today and available > 0:
            candidates.append((expiry, str(code), available))
    candidates.sort()
    plan, remaining = [], demand
    for expiry, code, available in candidates:
        if remaining == 0:
            break
        take = min(remaining, available)
        plan.append({"code": code, "take": take, "expiry": expiry.isoformat()})
        remaining -= take
    return {"plan": plan, "remaining": remaining,
            "status": "complete" if remaining == 0 else "insufficient"}


def reorder_suggestions(items: Iterable[dict]):
    """Aplica posición = disponible + en_orden - reservado por SKU: O(P)."""
    output = []
    for item in items:
        required = {"sku", "available", "on_order", "reserved", "minimum", "target"}
        if not required.issubset(item):
            raise ValueError("registro de SKU incompleto")
        values = [item[k] for k in required - {"sku"}]
        if any(not isinstance(x, int) or x < 0 for x in values):
            raise ValueError("cantidades deben ser enteros no negativos")
        position = item["available"] + item["on_order"] - item["reserved"]
        suggestion = max(0, item["target"] - position) if position <= item["minimum"] else 0
        output.append({"sku": item["sku"], "position": position, "suggestion": suggestion})
    return output


def verify_vertex_cover(graph: dict[Node, set[Node]], chosen: set[Node], k: int) -> bool:
    """Verifica certificado de Vertex Cover en O(V+E)."""
    if k < 0 or len(chosen) > k or not set(chosen).issubset(graph):
        return False
    for u, neighbours in graph.items():
        if not neighbours.issubset(graph):
            return False
        for v in neighbours:
            if u not in chosen and v not in chosen:
                return False
    return True


def exact_vertex_cover(graph: dict[Node, set[Node]], k: int):
    """Busca un certificado exacto en instancias pequeñas; peor caso O(2^V(V+E))."""
    vertices = tuple(graph)
    for size in range(min(k, len(vertices)) + 1):
        for subset in combinations(vertices, size):
            chosen = set(subset)
            if verify_vertex_cover(graph, chosen, k):
                return chosen
    return None

