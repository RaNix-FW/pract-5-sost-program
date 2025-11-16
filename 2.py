ves, rost = map(float,(input("Введите свой вес (в кг), и рост (в метрах) в одной строке через пробел: ")).split())

def calculate_imt(ves_calc, rost_calc):
    """
    Вычисляет ИМТ

    Args:
        ves_calc: вес
        rost_calc: рост

    Returns:
        imt: ИМТ
    """
    imt = ves_calc / (rost_calc ** 2)
    return imt

IdMassBody = calculate_imt(ves, rost)


print(f"ИМТ = {IdMassBody:.1f}")