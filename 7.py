FUEL_PRICE_PER_LITER = 49.5  # Цена бензина за литр в рублях
DISTANCE_UNIT = 100  # Единица расстояния для расчета расхода (км)

distance = float(input("Введите расстояние поездки (км): "))
fuel_consumption = float(input("Введите расход топлива (л/100км): "))

def calculate_fuel_consumption(distance_km, fuel_consumption_per_100km):
    """
    Рассчитывает количество и стоимость топлива для поездки.

    Args:
        distance_km (float): расстояние в километрах
        fuel_consumption_per_100km (float): расход топлива на 100 км в литрах

    Returns:
        tuple: (total_fuel_liters, total_cost) - общее количество топлива и общая стоимость
    """
    fuel_needed = distance_km * (fuel_consumption_per_100km / DISTANCE_UNIT)
    total_cost = fuel_needed * FUEL_PRICE_PER_LITER

    return fuel_needed, total_cost



fuel_amount, total_cost = calculate_fuel_consumption(distance, fuel_consumption)

print(" ")
print("РЕЗУЛЬТАТЫ РАСЧЕТА:")
print(" ")
print(f"Расстояние поездки: {distance:.1f} км")
print(f"Расход топлива: {fuel_consumption:.1f} л/100км")
print(f"Цена топлива: {FUEL_PRICE_PER_LITER:.1f} руб/л")
print(" ")
print(f"Необходимое количество топлива: {fuel_amount:.1f} л")
print(f"Общая стоимость поездки: {total_cost:.2f} руб")


