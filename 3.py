USD_InHands = float(input("Введите количество ваших USD, которое вы хотите конвертировать в рубли: "))
USD_TO_RUB = 81.36
def convert_usd_to_rub(amount_usd):
    """
    Конвертирует доллары (ваши) в рубли

        Args:
            amount_usd: колличество переводимых долларов
        Returns:
            rub_converted: переведённые доллары в рубли
    """
    rub_converted = amount_usd * USD_TO_RUB
    return rub_converted

RUB_InHands = convert_usd_to_rub(USD_InHands)
print(f"Ваши USD в RUB: {RUB_InHands}")