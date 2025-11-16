width_inp, height_inp = map(float,(input("Введите ширину и высоту прямоугольника через пробел (wight height) = ")).split())
radius_inp = float(input("Введите радиус круга = "))
pi = 3.14159

def calculate_rectangle_area(width, height):
    """
       Расчитывает площадь прямоугольника

           Args:
               width: ширина
           Returns:
               height: высота
       """
    s_pr_calc = width * height
    return s_pr_calc

def calculate_triangle_area(radius):
    """
       Конвертирует доллары (ваши) в рубли

           Args:
               amount_usd: колличество переводимых долларов
           Returns:
               rub_converted: переведённые доллары в рубли
       """
    s_cr_calc = pi * radius ** 2
    return s_cr_calc

s_pr = calculate_rectangle_area(width_inp, height_inp)
s_cr = calculate_triangle_area(radius_inp)

print(f"Площадь прямоугольника = {s_pr: ,.2f}; Площадь круга = {s_cr: ,.2f};")