from typing import List, Tuple
from enum import Enum

# Перечисление из задания
class ConnectionType(Enum):
    tire = 1
    ring = 2
    star = 3

# Листинг 11.1
def is_full_connected(v: int, r: int, links: List[Tuple[int, int]]) -> bool:
    # В полносвязном графе количество ребер: V * (V - 1) / 2
    expected_edges = v * (v - 1) // 2
    return r == expected_edges

# Листинг 11.2
def connection_type(v: int, r: int, links: List[Tuple[int, int]]) -> int:
    if is_full_connected(v, r, links):
        return 0 # Если полносвязная, не относится к 3 типам

    # Подсчитываем степени вершин (сколько связей у каждой вершины)
    degrees = {i: 0 for i in range(1, v + 1)}
    for u, w in links:
        degrees[u] += 1
        degrees[w] += 1

    # 1. Проверка на ЗВЕЗДУ (star):
    if r == v - 1:
        max_degree = max(degrees.values())
        min_degree = min(degrees.values())
        if max_degree == v - 1 and min_degree == 1:
            return ConnectionType.star.value

    # 2. Проверка на КОЛЬЦО (ring):
    if r == v:
        if all(deg == 2 for deg in degrees.values()):
            return ConnectionType.ring.value

    # 3. Проверка на ШИНУ (tire):
    if r == v - 1:
        degrees_count = list(degrees.values())
        if degrees_count.count(1) == 2 and degrees_count.count(2) == v - 2:
            return ConnectionType.tire.value
            
    return -1 # Если топология не определена