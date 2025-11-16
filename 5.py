
# Номиналы купюр
B5000, B2000, B1000, B500, B200, B100 = 5000, 2000, 1000, 500, 200, 100

Money_InBank = float(input("Введите сумму, которую вы хотите снять с своего счёта: "))

# Расчёт количества 5000-тысячных купюр
count_5000 = Money_InBank // B5000
remaining = Money_InBank % B5000

# Расчёт количества 2000-тысячных купюр
count_2000 = remaining // B2000
remaining = remaining % B2000

# Расчёт количества 1000-ых купюр
count_1000 = remaining // B1000
remaining = remaining % B1000

# Расчёт количества купюр по 500
count_500 = remaining // B500
remaining = remaining % B500

# Расчёт количества купюр по 200
count_200 = remaining // B200
remaining = remaining % B200

# Расчёт количества купюр по 100
count_100 = remaining // B100

print("Результат выдачи:")
print(f"5000 руб.: {count_5000} купюр")
print(f"2000 руб.: {count_2000} купюр")
print(f"1000 руб.: {count_1000} купюр")
print(f"500 руб.: {count_500} купюр")
print(f"200 руб.: {count_200} купюр")
print(f"100 руб.: {count_100} купюр")