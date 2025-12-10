"""
Лабораторная работа №11 "Вычисление приближённого значения интеграла"
Егунов, иу7 13b
"""

import math

def f(x):
    """Первая интегрируемая функция."""
    return x**2 + 2*x + 1

def g(x):
    """Вторая интегрируемая функция (для части 2)."""
    return 2*x + 3

def F(x):
    """Первообразная для функции f(x)."""
    return x**3/3 + x**2 + x

def G(x):
    """Первообразная для функции g(x)."""
    return x**2 + 3*x

def right_rectangle_method(func, a, b, n):
    """
    Вычисление интеграла методом правых прямоугольников.
    """
    if n <= 0:
        return None
    
    h = (b - a) / n
    integral = 0.0
    
    for i in range(1, n + 1):
        x_i = a + i * h
        integral += func(x_i)
    
    return integral * h

def three_eighths_method(func, a, b, n):
    """
    Вычисление интеграла методом 3/8.
    """
    if n <= 0 or n % 3 != 0:
        return None
    
    h = (b - a) / n
    integral = func(a) + func(b)
    
    for i in range(1, n):
        x_i = a + i * h
        if i % 3 == 0:
            integral += 2 * func(x_i)
        else:
            integral += 3 * func(x_i)
    
    return integral * 3 * h / 8

def difference_function(x):
    """Разность функций f(x) - g(x)."""
    return f(x) - g(x)

def find_intersection_bisection(func, a, b, epsilon=1e-6, max_iterations=100):
    """
    Поиск точки пересечения функций методом половинного деления.
    """
    if func(a) * func(b) > 0:
        return None
    
    for i in range(max_iterations):
        c = (a + b) / 2
        if abs(func(c)) < epsilon or (b - a) / 2 < epsilon:
            return c
        
        if func(a) * func(c) < 0:
            b = c
        else:
            a = c
    
    return (a + b) / 2

def find_intersection_points():
    """
    Поиск точек пересечения функций на отрезке [-20, 20].
    """
    intersection_points = []
    step = 2
    start = -20
    end = 20
    
    x_current = start
    while x_current < end:
        x_next = x_current + step
        if x_next > end:
            x_next = end
        
        if difference_function(x_current) * difference_function(x_next) <= 0:
            intersection = find_intersection_bisection(difference_function, x_current, x_next)
            if intersection is not None:
                intersection_points.append(intersection)
        
        x_current = x_next
    
    return intersection_points

def calculate_area_between_curves(a, b, epsilon):
    """
    Вычисление площади между кривыми f(x) и g(x) на отрезке [a, b].
    """
    def abs_difference(x):
        return abs(f(x) - g(x))
    
    n = 3
    while True:
        area_n = three_eighths_method(abs_difference, a, b, n)
        area_2n = three_eighths_method(abs_difference, a, b, 2 * n)
        
        if area_n is not None and area_2n is not None and abs(area_n - area_2n) < epsilon:
            break
        n *= 2
    
    return area_2n, 2 * n

def get_float_input(prompt):
    """
    Безопасный ввод вещественного числа.
    """
    while True:
        try:
            value = float(input(prompt))
            return value
        except ValueError:
            print("Ошибка: введите корректное число.")

def get_int_input(prompt):
    """
    Безопасный ввод целого числа.
    """
    while True:
        try:
            value = int(input(prompt))
            if value <= 0:
                print("Ошибка: число должно быть положительным.")
                continue
            return value
        except ValueError:
            print("Ошибка: введите корректное целое число.")

def format_value(value):
    """Форматирование значения для вывода в таблице."""
    if value is None:
        return "-"
    else:
        return f"{value:.6g}"

def get_valid_input():
    """
    Ввод параметров для графика
    """
    start = get_float_input('Введите начальное значение x: ')
    step = get_float_input('Введите шаг: ')
    end = get_float_input('Введите конечное значение x: ')
    
    if start == end:
        while start == end:
            print("Начало и конец не могут совпадать")
            start = get_float_input('Введите начало области определения: ')
            end = get_float_input('Введите конец области определения: ')
    
    while step == 0:
        step = get_float_input('Шаг не может быть нулевым. Введите шаг снова: ')
    
    while (start < end and step < 0) or (start > end and step > 0):
        step = get_float_input('Некорректный шаг. Введите шаг снова: ')
    
    return start, step, end

def print_function_table(start, step, end, func, func_name="f(x)"):
    """
    Печать таблицы значений функции
    """
    print(f'\nТаблица значений функции {func_name}:')
    print('-' * 22)
    print(f"|{'x':^10}|{func_name:^10}|")
    print('-' * 22)
    
    negative_count = 0
    function_values = []
    x_values = []
    num_steps = int((end - start) / step) + 1
    
    for i in range(num_steps):
        x = start + i * step
        if (step > 0 and x > end) or (step < 0 and x < end):
            break
            
        f_x = func(x)
        print(f'|{x:^10.3f}|{f_x:^10.3f}|')
        
        if f_x < 0:
            negative_count += 1
        function_values.append(f_x)
        x_values.append(x)
    
    print('-' * 22)
    print(f'Количество отрицательных значений: {negative_count}')
    return x_values, function_values

def create_graph(function_values, x_values, title="График функции"):
    """
    Построение текстового графика
    """
    ticks = int(input("\nВведите количество засечек (4-8): "))
    if ticks < 4 or ticks > 8:
        print("Ошибка: должно быть от 4 до 8 засечек. Установлено значение 4.")
        ticks = 4
    
    min_val = min(function_values)
    max_val = max(function_values)
    
    print(f"\n{title}:")
    graph_width = 80
    tick_positions = []
    tick_values = []
    
    for i in range(ticks):
        value = min_val + i * (max_val - min_val) / (ticks - 1)
        position = int(i * (graph_width - 1) / (ticks - 1))
        tick_positions.append(position)
        tick_values.append(f"{value:.2f}")
    
    tick_line = [" "] * (graph_width + 10)
    used_positions = set()
    for pos, val in zip(tick_positions, tick_values):
        current_pos = pos
        while any(abs(current_pos - used) < len(val) for used in used_positions):
            current_pos += 1
        for i, char in enumerate(val):
            if current_pos + i < len(tick_line):
                tick_line[current_pos + i] = char
        used_positions.add(current_pos)
    
    print("x       " + "".join(tick_line))
    print(" " * 8 + "─" * graph_width)
    
    for i, value in enumerate(function_values):
        x = x_values[i]
        position = int((value - min_val) / (max_val - min_val) * (graph_width - 1))
        graph_line = [" "] * graph_width
        
        zero_pos = int((0 - min_val) / (max_val - min_val) * (graph_width - 1))
        if 0 <= zero_pos < graph_width:
            graph_line[zero_pos] = "|"
        
        if 0 <= position < graph_width:
            graph_line[position] = "*"
        
        print(f"{x:6.2f}  │" + "".join(graph_line))

def plot_functions_comparison():
    """
    Графическое сравнение двух функций.
    """
    print("\nГрафическое сравнение функций f(x) и g(x)")
    start, step, end = get_valid_input()
    
    # Таблица и график для f(x)
    x_values, f_values = print_function_table(start, step, end, f, "f(x)")
    create_graph(f_values, x_values, "График функции f(x)")
    
    # Таблица и график для g(x)
    x_values, g_values = print_function_table(start, step, end, g, "g(x)")
    create_graph(g_values, x_values, "График функции g(x)")
    
    # Таблица и график для разности
    def diff_func(x):
        return f(x) - g(x)
    
    x_values, diff_values = print_function_table(start, step, end, diff_func, "f(x)-g(x)")
    create_graph(diff_values, x_values, "График разности функций f(x)-g(x)")

def main_part1():
    """Основная функция первой части программы."""
    print("Часть 1: Вычисление интеграла")
    print("Методы: правых прямоугольников и 3/8")
    print()
    
    # Ввод данных
    a = get_float_input("Введите начало отрезка интегрирования: ")
    b = get_float_input("Введите конец отрезка интегрирования: ")
    
    if a >= b:
        print("Ошибка: начало отрезка должно быть меньше конца.")
        return
    
    n1 = get_int_input("Введите количество участков разбиения N1: ")
    n2 = get_int_input("Введите количество участков разбиения N2: ")
    
    # Вычисление интегралов
    I1_right = right_rectangle_method(f, a, b, n1)
    I2_right = right_rectangle_method(f, a, b, n2)
    I1_38 = three_eighths_method(f, a, b, n1)
    I2_38 = three_eighths_method(f, a, b, n2)
    
    # Вывод таблицы
    print("\nРезультаты вычислений:")
    print(f"{'':<8} {'N1':<10} {'N2':<10}")
    print(f"{'Метод 1':<8} {format_value(I1_right):<10} {format_value(I2_right):<10}")
    print(f"{'Метод 2':<8} {format_value(I1_38):<10} {format_value(I2_38):<10}")
    
    # Вычисление точного значения
    exact_value = F(b) - F(a)
    print(f"\nТочное значение интеграла: {exact_value:.6g}")
    
    # Вычисление погрешностей
    print("\nАбсолютные погрешности:")
    errors_abs = []
    
    if I1_right is not None:
        error = abs(I1_right - exact_value)
        errors_abs.append(('Метод 1 (N1)', error, I1_right))
        print(f"Метод 1 (N1): {error:.6g}")
    
    if I2_right is not None:
        error = abs(I2_right - exact_value)
        errors_abs.append(('Метод 1 (N2)', error, I2_right))
        print(f"Метод 1 (N2): {error:.6g}")
    
    if I1_38 is not None:
        error = abs(I1_38 - exact_value)
        errors_abs.append(('Метод 2 (N1)', error, I1_38))
        print(f"Метод 2 (N1): {error:.6g}")
    
    if I2_38 is not None:
        error = abs(I2_38 - exact_value)
        errors_abs.append(('Метод 2 (N2)', error, I2_38))
        print(f"Метод 2 (N2): {error:.6g}")
    
    print("\nОтносительные погрешности (%):")
    for method_name, abs_error, approx_value in errors_abs:
        if exact_value != 0:
            rel_error = (abs_error / abs(exact_value)) * 100
            print(f"{method_name}: {rel_error:.6g}%")
        else:
            print(f"{method_name}: не определена (точное значение равно 0)")
    
    # Определение наиболее точного метода
    if errors_abs:
        most_accurate = min(errors_abs, key=lambda x: x[1])
        print(f"\nНаиболее точный метод: {most_accurate[0]} с абсолютной погрешностью {most_accurate[1]:.6g}")
        
        # Итерационное вычисление для менее точного метода
        other_methods = [m for m in errors_abs if m[0].split(' ')[0] != most_accurate[0].split(' ')[0]]
        if other_methods:
            less_accurate_method_name = other_methods[0][0].split(' ')[0]
            
            epsilon = get_float_input("\nВведите точность ε для итерационного вычисления: ")
            
            if less_accurate_method_name == 'Метод':
                if '1' in other_methods[0][0]:
                    # Для метода правых прямоугольников
                    n = 1
                    while True:
                        I_n = right_rectangle_method(f, a, b, n)
                        I_2n = right_rectangle_method(f, a, b, 2 * n)
                        
                        if I_n is not None and I_2n is not None and abs(I_n - I_2n) < epsilon:
                            break
                        n *= 2
                    
                    print(f"\nДля метода правых прямоугольников с точностью {epsilon}:")
                    print(f"Количество отрезков: {2 * n}")
                    print(f"Приближенное значение: {I_2n:.6g}")
                else:
                    # Для метода 3/8
                    n = 3
                    while True:
                        I_n = three_eighths_method(f, a, b, n)
                        I_2n = three_eighths_method(f, a, b, 2 * n)
                        
                        if I_n is not None and I_2n is not None and abs(I_n - I_2n) < epsilon:
                            break
                        n *= 2
                    
                    print(f"\nДля метода 3/8 с точностью {epsilon}:")
                    print(f"Количество отрезков: {2 * n}")
                    print(f"Приближенное значение: {I_2n:.6g}")

def main_part2():
    """Основная функция второй части программы."""
    print("\n" + "="*60)
    print("Часть 2: Поиск точек пересечения функций и вычисление площади")
    print("="*60)
    
    print("Функции:")
    print("f(x) = x² + 2x + 1")
    print("g(x) = 2x + 3")
    print()
    
    # Построение графиков для визуального сравнения
    plot_functions_comparison()
    
    # Поиск точек пересечения
    print("\nПоиск точек пересечения на отрезке [-20, 20]...")
    intersection_points = find_intersection_points()
    
    if len(intersection_points) < 2:
        print(f"Найдено {len(intersection_points)} точек пересечения.")
        print("Для вычисления площади замкнутой фигуры необходимо как минимум 2 точки пересечения.")
        return
    
    print(f"Найдены точки пересечения: {[f'{x:.6g}' for x in intersection_points]}")
    
    # Для вычисления площади берем первые две точки пересечения
    x1, x2 = intersection_points[0], intersection_points[1]
    print(f"Используем отрезок от x1 = {x1:.6g} до x2 = {x2:.6g}")
    
    # Вычисление площади с заданной точностью
    epsilon = get_float_input("Введите точность ε для вычисления площади: ")
    
    area, segments = calculate_area_between_curves(x1, x2, epsilon)
    
    print(f"\nРезультаты вычисления площади:")
    print(f"Площадь фигуры между кривыми: {area:.6g}")
    print(f"Количество отрезков разбиения: {segments}")
    print(f"Отрезок интегрирования: [{x1:.6g}, {x2:.6g}]")
    
    # График области между кривыми
    print("\nГрафик области между кривыми:")
    start, step, end = x1, (x2 - x1) / 20, x2
    x_values, area_values = print_function_table(start, step, end, 
                                                lambda x: abs(f(x) - g(x)), 
                                                "|f(x)-g(x)|")
    create_graph(area_values, x_values, "График площади между кривыми")

def main():
    """Главная функция программы."""
    print("Лабораторная работа №10 'Вычисление приближённого значения интеграла'")
    
    # Выбор части программы
    print("\nВыберите часть программы:")
    print("1 - Вычисление интеграла (обязательная часть)")
    print("2 - Поиск точек пересечения и вычисление площади (дополнительная часть)")
    print("3 - Выполнить обе части")
    print("4 - Графическое сравнение функций")
    
    choice = input("Введите номер выбора (1-4): ").strip()
    
    if choice == "1":
        main_part1()
    elif choice == "2":
        main_part2()
    elif choice == "3":
        main_part1()
        main_part2()
    elif choice == "4":
        plot_functions_comparison()
    else:
        print("Неверный выбор. Выполняется часть 1.")
        main_part1()

if __name__ == "__main__":
    main()