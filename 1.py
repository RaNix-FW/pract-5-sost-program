income = float(input("Введите свой годовой доход: "))

def calculate_nalog(income_money):

    """
    Вычисляет сумму налога

    Args:
        income_money: доход за год

    Returns:
        stavka_result: сумма налога
    """

    stavka_result = income_money * 0.13
    return stavka_result

def calculate_with_nalog(income_money, stavka_res):
    """
        Вычисляет сумму на руки (с налогом)

        Args:
            income_money: доход за год
            stavka_res: сумма налога
        Returns:
            summa_s_nalogom: сумма на руки
        """
    summa_s_nalogom = income_money - stavka_res
    return summa_s_nalogom

stavka = calculate_nalog(income)
summa_ruki_result = calculate_with_nalog(income, stavka)



print(f"Общий доход: {income:,.2f} руб.")
print(f"Налог: {stavka:,.2f} руб.")
print(f"Послек налога на руки: {summa_ruki_result:,.2f} руб.")