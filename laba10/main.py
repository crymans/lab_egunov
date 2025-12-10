import random
import time
from copy import deepcopy
import numpy as np

def bubble_sort_with_flag(arr):
    """Сортировка пузырьком с флагом"""
    n = len(arr)
    comparisons = 0
    swaps = 0
    
    for i in range(n - 1):
        swapped = False
        for j in range(n - 1 - i):
            comparisons += 1
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swaps += 1
                swapped = True
        if not swapped:
            break
    
    return arr, swaps, comparisons

def generate_random_array(size):
    return [random.randint(-1000, 1000) for _ in range(size)]

def generate_sorted_array(size):
    return list(range(size))

def generate_reverse_sorted_array(size):
    return list(range(size, 0, -1))

def measure_sorting(array):
    arr_copy = deepcopy(array)
    start_time = time.perf_counter()
    sorted_arr, swaps, comparisons = bubble_sort_with_flag(arr_copy)
    end_time = time.perf_counter()
    return end_time - start_time, swaps

def get_valid_input():
    """Ввод параметров для построения графика с проверкой корректности"""
    while True:
        try:
            start = int(input('Введите начальное значение N: '))
            step = int(input('Введите шаг: '))
            end = int(input('Введите конечное значение N: '))
            
            if start == end:
                print("Начало и конец не могут совпадать")
                continue
            
            if step == 0:
                print("Шаг не может быть нулевым")
                continue
            
            if (start < end and step < 0) or (start > end and step > 0):
                print("Некорректный шаг")
                continue
            
            return start, step, end
        except ValueError:
            print("Ошибка: введите целые числа!")

def calculate_sorting_time(n, array_type):
    """Вычисление времени сортировки для заданного размера и типа массива"""
    if array_type == "sorted":
        arr = generate_sorted_array(n)
    elif array_type == "random":
        arr = generate_random_array(n)
    else:  # reverse
        arr = generate_reverse_sorted_array(n)
    
    time_taken, _ = measure_sorting(arr)
    return time_taken

def print_table(start, step, end, array_type):
    """Вывод таблицы значений времени сортировки"""
    print(f'\nТип массива: {array_type}')
    print('-' * 30)
    print(f"|{'N':^10}|{'Время (сек)':^15}|")
    print('-' * 30)
    
    times = []
    num_steps = int((end - start) / step) + 1
    
    for i in range(num_steps):
        n = start + i * step
        if (step > 0 and n > end) or (step < 0 and n < end):
            break
            
        time_val = calculate_sorting_time(n, array_type)
        print(f'|{n:^10}|{time_val:^15.6f}|')
        times.append(time_val)
    
    print('-' * 30)
    return times

def create_graph(function_values, start, step, array_type):
    """Построение текстового графика согласно заданному принципу"""
    ticks = int(input("\nВведите количество засечек (4-8): "))
    if ticks < 4 or ticks > 8:
        print("Ошибка: должно быть от 4 до 8 засечек")
        return
    
    min_val = min(function_values)
    max_val = max(function_values)
    
    print(f"\nГрафик времени сортировки ({array_type}):")
    graph_width = 80
    tick_positions = []
    tick_values = []
    
    # Создаем засечки
    for i in range(ticks):
        value = min_val + i * (max_val - min_val) / (ticks - 1)
        position = int(i * (graph_width - 1) / (ticks - 1))
        tick_positions.append(position)
        tick_values.append(f"{value:.6f}")
    
    # Создаем строку с засечками
    tick_line = [" "] * (graph_width + 20)
    used_positions = set()
    
    for pos, val in zip(tick_positions, tick_values):
        current_pos = pos
        # Ищем свободную позицию для подписи
        while any(abs(current_pos - used) < len(val) for used in used_positions):
            current_pos += 1
        # Размещаем подпись
        for i, char in enumerate(val):
            if current_pos + i < len(tick_line):
                tick_line[current_pos + i] = char
        used_positions.add(current_pos)
    
    # Выводим заголовок и ось значений
    print("N       " + "".join(tick_line))
    print(" " * 8 + "─" * graph_width)
    
    # Выводим график
    n_value = start
    for time_val in function_values:
        # Вычисляем позицию на графике
        if max_val - min_val > 0:
            position = int((time_val - min_val) / (max_val - min_val) * (graph_width - 1))
        else:
            position = 0
        
        # Создаем строку графика
        graph_line = [" "] * graph_width
        
        # Отмечаем ноль если он в диапазоне
        zero_pos = int((0 - min_val) / (max_val - min_val) * (graph_width - 1))
        if 0 <= zero_pos < graph_width:
            graph_line[zero_pos] = "|"
        
        # Ставим точку на графике
        if 0 <= position < graph_width:
            graph_line[position] = "*"
        
        # Выводим строку
        print(f"{n_value:6d}  │" + "".join(graph_line))
        n_value += step

def part2_with_graph():
    """Основная функция для части 2 с построением графиков"""
    print("\n--- ЧАСТЬ 2: ПОСТРОЕНИЕ ГРАФИКОВ ---")
    
    # Ввод параметров
    start, step, end = get_valid_input()
    
    # Исследование для трех типов массивов
    array_types = [
        ("Упорядоченный", "sorted"),
        ("Случайный", "random"), 
        ("Обратно упорядоченный", "reverse")
    ]
    
    all_times = {}
    
    for type_name, type_code in array_types:
        print(f"\n{'-'*50}")
        print(f"Исследование для {type_name.lower()} массива")
        times = print_table(start, step, end, type_code)
        all_times[type_code] = times
        

        create_graph(times, start, step, type_name)
    
    print("\n" + "="*80)
    print("СВОДНАЯ ТАБЛИЦА РЕЗУЛЬТАТОВ")
    print("="*80)
    
    header = "N"
    n_value = start
    num_steps = int((end - start) / step) + 1
    for i in range(num_steps):
        if (step > 0 and n_value > end) or (step < 0 and n_value < end):
            break
        header += f"{n_value:>12}"
        n_value += step
    print(header)
    
    for type_name, type_code in array_types:
        row = f"{type_name:<20}"
        for time_val in all_times[type_code]:
            row += f"{time_val:>12.6f}"
        print(row)
    
    print("="*80)


import random
import time
from copy import deepcopy

def bubble_sort_with_flag(arr):
    """
    Сортировка пузырьком с флагом
    Возвращает отсортированный массив и количество перестановок
    """
    n = len(arr)
    comparisons = 0
    swaps = 0
    
    for i in range(n - 1):
        swapped = False  # Флаг, отслеживающий были ли перестановки
        for j in range(n - 1 - i):
            comparisons += 1
            if arr[j] > arr[j + 1]:
                # Перестановка элементов
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swaps += 1
                swapped = True
        
        # Если перестановок не было, массив отсортирован
        if not swapped:
            break
    
    return arr, swaps, comparisons

def input_array():
    """Ввод массива от пользователя с проверкой корректности"""
    while True:
        try:
            input_str = input("Введите элементы массива через пробел: ")
            if not input_str.strip():
                print("Ошибка: массив не может быть пустым!")
                continue
            
            arr = list(map(int, input_str.split()))
            return arr
        except ValueError:
            print("Ошибка: введите только целые числа, разделенные пробелами!")

def input_positive_int(prompt):
    """Ввод положительного целого числа с проверкой корректности"""
    while True:
        try:
            value = int(input(prompt))
            if value <= 0:
                print("Ошибка: введите положительное число!")
                continue
            return value
        except ValueError:
            print("Ошибка: введите целое число!")

def generate_random_array(size):
    """Генерация случайного массива заданного размера"""
    return [random.randint(-1000, 1000) for _ in range(size)]

def generate_sorted_array(size):
    """Генерация отсортированного массива"""
    return list(range(size))

def generate_reverse_sorted_array(size):
    """Генерация массива, отсортированного в обратном порядке"""
    return list(range(size, 0, -1))

def measure_sorting(array):
    arr_copy = deepcopy(array)
    start_time = time.perf_counter()
    sorted_arr, swaps, comparisons = bubble_sort_with_flag(arr_copy)
    end_time = time.perf_counter()
    return end_time - start_time, swaps

def print_table(results, sizes):
    print("="*80)
    
    # Заголовок таблицы
    header = f"{'Тип массива':<25} {'N1=' + str(sizes[0]):<20} {'N2=' + str(sizes[1]):<20} {'N3=' + str(sizes[2]):<20}"
    print(header)
    subheader = f"{'':<25} {'время':<8} {'перест.':<8} {'время':<8} {'перест.':<8} {'время':<8} {'перест.':<8}"
    print(subheader)
    
    # Данные таблицы
    types = ["Упорядоченный список", "Случайный список", "Обратно упорядоченный"]
    for i, type_name in enumerate(types):
        row = f"{type_name:<25}"
        for j in range(3):
            time_val = results[i][j][0]
            swaps_val = results[i][j][1]
            row += f"{time_val:>8.6f} {swaps_val:>8} "
        print(row)
    
    print("="*80)

def main():
    print("ЛАБОРАТОРНАЯ РАБОТА №10")
    print("Исследование метода сортировки 'пузырьком с флагом'")
    print("-" * 60)
    
    # Этап 1: Демонстрация работы алгоритма
    print("\n--- ЭТАП 1: ДЕМОНСТРАЦИЯ РАБОТЫ АЛГОРИТМА ---")
    user_array = input_array()
    
    print(f"\nИсходный массив: {user_array}")
    
    # Создаем копию для сортировки
    array_to_sort = deepcopy(user_array)
    sorted_array, swaps, comparisons = bubble_sort_with_flag(array_to_sort)
    
    print(f"Отсортированный массив: {sorted_array}")
    print(f"Количество перестановок: {swaps}")
    print(f"Количество сравнений: {comparisons}")
    
    # Этап 2: Исследование производительности
    print("\n--- ЭТАП 2: ИССЛЕДОВАНИЕ ПРОИЗВОДИТЕЛЬНОСТИ ---")
    
    # Ввод размеров массивов
    print("\nВведите три размерности массивов для исследования:")
    n1 = input_positive_int("Введите N1: ")
    n2 = input_positive_int("Введите N2: ")
    n3 = input_positive_int("Введите N3: ")
    
    sizes = [n1, n2, n3]
    
    # Подготовка данных для исследования
    test_cases = [
        ("Упорядоченный", [generate_sorted_array(n) for n in sizes]),
        ("Случайный", [generate_random_array(n) for n in sizes]),
        ("Обратный", [generate_reverse_sorted_array(n) for n in sizes])
    ]
    
    # Проведение измерений
    results = []
    for type_name, arrays in test_cases:
        type_results = []
        for arr in arrays:
            time_taken, swaps_count = measure_sorting(arr)
            type_results.append((time_taken, swaps_count))
        results.append(type_results)
    
    # Вывод результатов
    print_table(results, sizes)
    
    response = input("\nХотите перейти к части 2 (построение графиков)? (y/n): ")
    if response.lower() == 'y':
        part2_with_graph()

if __name__ == "__main__":
    main()