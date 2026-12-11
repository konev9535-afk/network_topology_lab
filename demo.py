from main import is_full_connected, connection_type, ConnectionType

print("--- Тестирование функции is_full_connected ---")
# Пример 1: Полносвязный граф (4 вершины, 6 ребер)
v1, r1 = 4, 6
links1 = [(1,2), (1,3), (1,4), (2,3), (2,4), (3,4)]
print(f"Вершины: {v1}, Ребра: {r1}. Полносвязная? {is_full_connected(v1, r1, links1)}")

# Пример 2: Не полносвязный граф
v2, r2 = 3, 2
links2 = [(1,2), (2,3)]
print(f"Вершины: {v2}, Ребра: {r2}. Полносвязная? {is_full_connected(v2, r2, links2)}")


print("\n--- Тестирование функции connection_type ---")
# Пример 3: Шина (tire) - 4 вершины, 3 ребра (цепочка)
v3, r3 = 4, 3
links3 = [(1,2), (2,3), (3,4)]
type3 = connection_type(v3, r3, links3)
print(f"Шина. Ожидалось {ConnectionType.tire.value}, получено: {type3}")

# Пример 4: Кольцо (ring) - 4 вершины, 4 ребра
v4, r4 = 4, 4
links4 = [(1,2), (2,3), (3,4), (4,1)]
type4 = connection_type(v4, r4, links4)
print(f"Кольцо. Ожидалось {ConnectionType.ring.value}, получено: {type4}")

# Пример 5: Звезда (star) - 4 вершины, 3 ребра (центр - 1)
v5, r5 = 4, 3
links5 = [(1,2), (1,3), (1,4)]
type5 = connection_type(v5, r5, links5)
print(f"Звезда. Ожидалось {ConnectionType.star.value}, получено: {type5}")