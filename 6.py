print("Введите координаты трех вершин треугольника:")

x1, y1 = map(float, input("Координаты точки A (x y): ").split())
x2, y2 = map(float, input("Координаты точки B (x y): ").split())
x3, y3 = map(float, input("Координаты точки C (x y): ").split())

def calculate_distance(x1, y1, x2, y2):
    """
    Вычисляет расстояние между двумя точками на плоскости.

    Args:
        x1 (float): x-координата первой точки
        y1 (float): y-координата первой точки
        x2 (float): x-координата второй точки
        y2 (float): y-координата второй точки

    Returns:
        rast_dots: расстояние между точками
    """
    rast_dots = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5
    return rast_dots


def calculate_triangle_area(a, b, c):
    """
    Вычисляет площадь треугольника по трем сторонам по формуле Герона.

    Args:
        a (float): длина первой стороны
        b (float): длина второй стороны
        c (float): длина третьей стороны

    Returns:
        s_triangle: площадь треугольника (по формуле Герона)
    """
    # Вычисляем полупериметр
    p = (a + b + c) / 2

    s_triangle = (p * (p - a) * (p - b) * (p - c)) ** 0.5
    return s_triangle

# Вычисляем длины сторон треугольника
side_ab = calculate_distance(x1, y1, x2, y2)
side_bc = calculate_distance(x2, y2, x3, y3)
side_ca = calculate_distance(x3, y3, x1, y1)

# Вычисляем площадь треугольника
area = calculate_triangle_area(side_ab, side_bc, side_ca)

print("РЕЗУЛЬТАТЫ ВЫЧИСЛЕНИЙ:")
print(f"Длина стороны AB: {side_ab:.2f}")
print(f"Длина стороны BC: {side_bc:.2f}")
print(f"Длина стороны CA: {side_ca:.2f}")
print(f"Итоговая площадь треугольника: {area:.2f}")
