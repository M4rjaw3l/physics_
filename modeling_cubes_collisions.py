import math

def elastic_collision_velocities(m1, m2, v1, v2):
    v1p = ((m1 - m2) * v1 + 2 * m2 * v2) / (m1 + m2)
    v2p = ((m2 - m1) * v2 + 2 * m1 * v1) / (m1 + m2)
    return v1p, v2p

def simulate(m1, m2, v1, v2):
    total = 0
    wall = 0
    block = 0
    while True:
        if v1 < 0:
            v1 = -v1
            total += 1
            wall += 1
            continue
        if v1 > v2:
            v1, v2 = elastic_collision_velocities(m1, m2, v1, v2)
            total += 1
            block += 1
            continue
        break
    return total, wall, block


m1 = float(input("Введите массу m1: "))
m2 = float(input("Введите массу m2: "))
v0 = float(input("Введите начальную скорость тела m2 (v0): "))


v1 = 0.0
v2 = -abs(v0)

total, wall, block = simulate(m1, m2, v1, v2)

print(f"Количество столкновений со стенкой: {wall}")
print(f"Количество столкновений с телом m2: {block}")
print(f"Общее количество столкновений N = {total}")
