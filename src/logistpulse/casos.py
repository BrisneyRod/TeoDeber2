"""Resolutores de referencia y verificadores para los diez casos del simulador.

Las búsquedas factoriales/exponenciales se destinan a instancias de juguete.
Los verificadores aceptan certificados candidatos y no dependen del buscador.
"""
from itertools import permutations, product, combinations


def reachable(graph, source, target):
    if source not in graph or target not in graph:
        raise ValueError("origen/destino desconocido")
    seen, stack = {source}, [source]
    while stack:
        u = stack.pop()
        if u == target:
            return True
        for v in graph[u]:
            if v not in graph:
                raise ValueError("vértice no declarado")
            if v not in seen:
                seen.add(v); stack.append(v)
    return False


def max_flow(capacity, source, sink):
    if source not in capacity or sink not in capacity or source == sink:
        raise ValueError("fuente y sumidero deben ser distintos y declarados")
    residual = {u: dict(vs) for u, vs in capacity.items()}
    for u, edges in residual.items():
        for v, c in edges.items():
            if v not in residual or not isinstance(c, int) or c < 0:
                raise ValueError("capacidad o vértice inválido")
            residual[v].setdefault(u, 0)
    total = 0
    while True:
        parent, queue = {source: None}, [source]
        for u in queue:
            for v, c in residual[u].items():
                if c > 0 and v not in parent:
                    parent[v] = u; queue.append(v)
        if sink not in parent:
            return total
        amount, v = float("inf"), sink
        while v != source:
            u = parent[v]; amount = min(amount, residual[u][v]); v = u
        v = sink
        while v != source:
            u = parent[v]; residual[u][v] -= amount; residual[v][u] += amount; v = u
        total += amount


def verify_isomorphism(a, b, mapping):
    n = len(a)
    return (len(b) == n and len(mapping) == n and set(mapping) == set(range(n))
            and all(len(row) == n for row in a) and all(len(row) == n for row in b)
            and all(bool(a[i][j]) == bool(b[mapping[i]][mapping[j]])
                    for i in range(n) for j in range(n)))


def find_isomorphism(a, b):
    if len(a) != len(b):
        return None
    for p in permutations(range(len(a))):
        if verify_isomorphism(a, b, p):
            return p
    return None


def verify_factor(n, bound, d):
    return isinstance(n, int) and isinstance(bound, int) and isinstance(d, int) and 2 <= d <= bound and n % d == 0


def find_factor(n, bound):
    if n < 0 or bound < 0:
        raise ValueError("N y B deben ser no negativos")
    return next((d for d in range(2, bound + 1) if verify_factor(n, bound, d)), None)


def verify_discrete_log(p, g, h, bound, x):
    return (all(isinstance(v, int) for v in (p, g, h, bound, x)) and p > 1
            and 0 <= x <= bound and pow(g, x, p) == h % p)


def find_discrete_log(p, g, h, bound):
    if p <= 1 or bound < 0:
        raise ValueError("parámetros fuera de dominio")
    return next((x for x in range(bound + 1) if verify_discrete_log(p, g, h, bound, x)), None)


def verify_nontrivial_automorphism(graph, mapping):
    n = len(graph)
    if len(mapping) != n or set(mapping) != set(range(n)) or tuple(mapping) == tuple(range(n)):
        return False
    return all(bool(graph[i][j]) == bool(graph[mapping[i]][mapping[j]])
               for i in range(n) for j in range(n))


def find_nontrivial_automorphism(graph):
    for p in permutations(range(len(graph))):
        if verify_nontrivial_automorphism(graph, p):
            return p
    return None


def verify_3sat(clauses, assignment):
    """Literal entero: positivo x_i, negativo ¬x_i; claves 1..n."""
    try:
        return all(any(assignment[abs(lit)] == (lit > 0) for lit in clause) for clause in clauses)
    except (KeyError, TypeError):
        return False


def solve_3sat(clauses, variables):
    for bits in product((False, True), repeat=variables):
        assignment = {i + 1: bits[i] for i in range(variables)}
        if verify_3sat(clauses, assignment):
            return assignment
    return None


def verify_tsp(dist, limit, tour):
    n = len(dist)
    if len(tour) != n + 1 or tour[0] != tour[-1] or set(tour[:-1]) != set(range(n)):
        return False
    if any(len(row) != n for row in dist):
        return False
    return sum(dist[tour[i]][tour[i + 1]] for i in range(n)) <= limit


def solve_tsp(dist, limit):
    n = len(dist)
    if n == 0 or any(len(row) != n for row in dist):
        raise ValueError("matriz cuadrada no vacía requerida")
    for rest in permutations(range(1, n)):
        tour = (0,) + rest + (0,)
        if verify_tsp(dist, limit, tour):
            return tour
    return None


def reduce_clique_to_vertex_cover(graph, k):
    """Instancia complementaria: clique de tamaño k <=> VC en complemento de tamaño n-k."""
    vertices = set(graph)
    complement = {u: {v for v in vertices if v != u and v not in graph[u]} for u in vertices}
    return complement, len(vertices) - k


def solve_vertex_cover(graph, k):
    vertices = tuple(graph)
    for size in range(min(k, len(vertices)) + 1):
        for subset in combinations(vertices, size):
            chosen = set(subset)
            if all(u in chosen or v in chosen for u, ns in graph.items() for v in ns):
                return chosen
    return None

