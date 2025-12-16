"""
Лабораторная работа №15 "Бинарные файлы"
Вариант: 1.1 (Удаление нулевых, Вставка после кратных трём)
Автор: [Ваше имя]
Группа: [Ваша группа]
Дата: [Дата выполнения]

Программа для работы с бинарными файлами из целых 32-битных чисел.
Включает 3 независимые подпрограммы:
1. Удаление всех нулевых элементов (вариант 1)
2. Вставка удвоенных значений после элементов, кратных трём (вариант 1)
3. Сортировка файла методом пузырька (из л/р 11)

ВАЖНО: Файлы в память целиком не читаются, обработка поэлементно.
"""

import struct
import os
import sys

def print_menu():
    """Вывод главного меню программы"""
    print("\n" + "="*60)
    print("Лабораторная работа №15 'Бинарные файлы'")
    print("Вариант: 1.1 (Удаление нулевых, Вставка после кратных трём)")
    print("="*60)
    print("1. Задание 1: Удаление всех нулевых элементов (один проход)")
    print("2. Задание 2: Вставка удвоенных значений после кратных трём")
    print("3. Задание 3: Сортировка файла методом пузырька")
    print("4. Просмотр содержимого файла")
    print("5. Выход")
    print("="*60)

def input_numbers_to_file(filename, require_input=False):
    """
    Запись чисел в бинарный файл.
    Если файл существует и не пустой И не требуется обязательный ввод - используем существующие данные
    Если require_input=True или файл пустой/не существует - запрашиваем ввод
    Возвращает True если файл содержит данные (старые или новые)
    """
    # Проверяем, существует ли файл и не пустой ли он
    file_exists = os.path.exists(filename)
    file_not_empty = False
    
    if file_exists:
        try:
            with open(filename, 'rb') as f:
                # Проверяем, есть ли данные в файле
                data = f.read(4)  # Читаем первый элемент
                file_not_empty = bool(data)
        except:
            file_not_empty = False
    
    # Если файл существует, не пустой и не требуется обязательный ввод - используем существующие данные
    if file_exists and file_not_empty and not require_input:
        print(f"\nФайл '{filename}' уже содержит данные.")
        choice = input("Использовать существующие данные? (y/n): ").strip().lower()
        if choice == 'y' or choice == 'д':  # Поддержка русского и английского
            print("Используем существующие данные из файла.")
            return True  # Файл уже содержит данные
    
    # В противном случае запрашиваем ввод новых данных
    print("\n" + "-"*40)
    print("ВВОД ДАННЫХ В ФАЙЛ")
    print("-"*40)
    
    while True:
        try:
            numbers_input = input("Введите целые числа через пробел: ").strip()
            if not numbers_input:
                print("Ошибка: ввод не может быть пустым!")
                continue
                
            numbers = list(map(int, numbers_input.split()))
            break
        except ValueError:
            print("Ошибка: вводите только целые числа!")
        except KeyboardInterrupt:
            print("\nВвод отменен.")
            return False
    
    # Запись чисел в бинарный файл
    try:
        with open(filename, 'wb') as f:
            for num in numbers:
                # Упаковка 32-битного целого числа
                f.write(struct.pack('i', num))
        
        print(f"✓ Файл '{filename}' успешно создан/перезаписан.")
        print(f"✓ Записано чисел: {len(numbers)}")
        print(f"✓ Введенные числа: {numbers}")
        return True
    except Exception as e:
        print(f"✗ Ошибка при записи файла: {e}")
        return False

def print_file_contents(filename, description="Содержимое файла"):
    """
    Печать содержимого бинарного файла.
    НЕ хранит данные в памяти, выводит по мере чтения.
    Возвращает количество элементов в файле.
    """
    print(f"\n{'='*40}")
    print(description)
    print('='*40)
    
    if not os.path.exists(filename):
        print(f"Файл '{filename}' не существует!")
        return 0
    
    try:
        with open(filename, 'rb') as f:
            count = 0
            
            print("Элементы файла:")
            while True:
                # Чтение по одному числу (4 байта)
                data = f.read(4)
                if not data:
                    break
                
                # Распаковка 32-битного целого числа
                num = struct.unpack('i', data)[0]
                print(f"  [{count:3d}] = {num:6d}")
                count += 1
            
            if count == 0:
                print("Файл пуст.")
            else:
                print(f"\nВсего элементов: {count}")
            
            return count
    except Exception as e:
        print(f"Ошибка при чтении файла: {e}")
        return 0

def count_zeros_in_file(filename):
    """Подсчет нулевых элементов в файле без загрузки в память."""
    if not os.path.exists(filename):
        return 0
    
    zero_count = 0
    try:
        with open(filename, 'rb') as f:
            while True:
                data = f.read(4)
                if not data:
                    break
                
                num = struct.unpack('i', data)[0]
                if num == 0:
                    zero_count += 1
    except:
        pass
    
    return zero_count

def count_multiples_of_three_in_file(filename):
    """Подсчет элементов, кратных 3, в файле без загрузки в память."""
    if not os.path.exists(filename):
        return 0
    
    count = 0
    try:
        with open(filename, 'rb') as f:
            while True:
                data = f.read(4)
                if not data:
                    break
                
                num = struct.unpack('i', data)[0]
                if num % 3 == 0:
                    count += 1
    except:
        pass
    
    return count

def task1_delete_zeros(filename):
    """
    ЗАДАНИЕ 1: Удалить все нулевые элементы за один проход по файлу.
    Не хранит файл в памяти, работает поэлементно.
    """
    print("\n" + "="*60)
    print("ЗАДАНИЕ 1: Удаление всех нулевых элементов")
    print("="*60)
    
    # Проверяем, есть ли данные в файле
    if not os.path.exists(filename):
        print(f"Файл '{filename}' не существует. Требуется ввод данных.")
        if not input_numbers_to_file(filename, require_input=True):
            return
    else:
        # Проверяем, не пустой ли файл
        with open(filename, 'rb') as f:
            if f.read(1):  # Проверяем, есть ли хоть один байт
                f.seek(0)
                # Файл не пустой, предлагаем использовать существующие данные
                if not input_numbers_to_file(filename, require_input=False):
                    return
            else:
                # Файл пустой, запрашиваем ввод
                print("Файл существует, но пуст. Требуется ввод данных.")
                if not input_numbers_to_file(filename, require_input=True):
                    return
    
    # Шаг 1: Показ исходных данных
    print("\n" + "-"*40)
    print("ИСХОДНЫЕ ДАННЫЕ:")
    print("-"*40)
    original_count = print_file_contents(filename, "До удаления нулей")
    
    if original_count == 0:
        print("Файл пуст. Нет данных для обработки.")
        return
    
    # Подсчет нулей в исходных данных (без загрузки в память)
    zero_count = count_zeros_in_file(filename)
    print(f"Найдено нулевых элементов: {zero_count}")
    
    if zero_count == 0:
        print("\n✓ Нулевых элементов не найдено. Файл не изменен.")
        return
    
    # Шаг 2: Удаление нулевых элементов (один проход, без загрузки в память)
    temp_filename = filename + ".tmp"
    deleted_count = 0
    kept_count = 0
    
    try:
        with open(filename, 'rb') as src, open(temp_filename, 'wb') as dst:
            while True:
                data = src.read(4)
                if not data:
                    break
                
                num = struct.unpack('i', data)[0]
                
                # Если число не равно нулю - записываем в новый файл
                if num != 0:
                    dst.write(data)
                    kept_count += 1
                else:
                    deleted_count += 1
        
        # Заменяем исходный файл временным
        os.replace(temp_filename, filename)
        
        print(f"\n✓ Удалено нулевых элементов: {deleted_count}")
        print(f"✓ Оставлено элементов: {kept_count}")
        
        # Шаг 3: Показ результата
        print("\n" + "-"*40)
        print("РЕЗУЛЬТАТ:")
        print("-"*40)
        print_file_contents(filename, "После удаления нулей")
        
    except Exception as e:
        print(f"✗ Ошибка при обработке файла: {e}")
        if os.path.exists(temp_filename):
            os.remove(temp_filename)

def task2_insert_doubled_after_multiples_of_three(filename):
    """
    ЗАДАНИЕ 2: После каждого числа, кратного трём, добавить его удвоенное значение.
    Не хранит весь файл в памяти, работает поэлементно с временным файлом.
    """
    print("\n" + "="*60)
    print("ЗАДАНИЕ 2: Вставка удвоенных значений после чисел, кратных трём")
    print("="*60)
    
    # Проверяем, есть ли данные в файле
    if not os.path.exists(filename):
        print(f"Файл '{filename}' не существует. Требуется ввод данных.")
        if not input_numbers_to_file(filename, require_input=True):
            return
    else:
        # Проверяем, не пустой ли файл
        with open(filename, 'rb') as f:
            if f.read(1):  # Проверяем, есть ли хоть один байт
                f.seek(0)
                # Файл не пустой, предлагаем использовать существующие данные
                if not input_numbers_to_file(filename, require_input=False):
                    return
            else:
                # Файл пустой, запрашиваем ввод
                print("Файл существует, но пуст. Требуется ввод данных.")
                if not input_numbers_to_file(filename, require_input=True):
                    return
    
    # Шаг 1: Показ исходных данных
    print("\n" + "-"*40)
    print("ИСХОДНЫЕ ДАННЫЕ:")
    print("-"*40)
    original_count = print_file_contents(filename, "До вставки")
    
    if original_count == 0:
        print("Файл пуст. Нет данных для обработки.")
        return
    
    # Подсчет чисел, кратных трём (без загрузки в память)
    multiples_count = count_multiples_of_three_in_file(filename)
    print(f"Найдено чисел, кратных трём: {multiples_count}")
    
    if multiples_count == 0:
        print("\n✓ Чисел, кратных трём, не найдено. Файл не изменен.")
        return
    
    # Шаг 2: Вставка удвоенных значений (два прохода, без загрузки всего файла в память)
    # Первый проход: чтение исходного файла и запись во временный с вставками
    temp_filename = filename + ".tmp"
    inserted_count = 0
    
    try:
        with open(filename, 'rb') as src, open(temp_filename, 'wb') as dst:
            while True:
                data = src.read(4)
                if not data:
                    break
                
                num = struct.unpack('i', data)[0]
                
                # Записываем текущий элемент
                dst.write(data)
                
                # Если число кратно трём, добавляем его удвоенное значение
                if num % 3 == 0:
                    doubled = num * 2
                    dst.write(struct.pack('i', doubled))
                    inserted_count += 1
        
        # Заменяем исходный файл временным
        os.replace(temp_filename, filename)
        
        print(f"\n✓ Вставлено удвоенных значений: {inserted_count}")
        print(f"✓ Исходный размер: {original_count} элементов")
        print(f"✓ Новый размер: {original_count + inserted_count} элементов")
        
        # Шаг 3: Показ результата
        print("\n" + "-"*40)
        print("РЕЗУЛЬТАТ:")
        print("-"*40)
        print_file_contents(filename, "После вставки удвоенных значений")
        
    except Exception as e:
        print(f"✗ Ошибка при обработке файла: {e}")
        if os.path.exists(temp_filename):
            os.remove(temp_filename)

def task3_bubble_sort(filename):
    """
    ЗАДАНИЕ 3: Сортировка файла методом пузырька (из л/р 11).
    Не хранит файл в памяти, работает с прямым доступом.
    """
    print("\n" + "="*60)
    print("ЗАДАНИЕ 3: Сортировка файла методом пузырька")
    print("="*60)
    
    # Проверяем, есть ли данные в файле
    if not os.path.exists(filename):
        print(f"Файл '{filename}' не существует. Требуется ввод данных.")
        if not input_numbers_to_file(filename, require_input=True):
            return
    else:
        # Проверяем, не пустой ли файл
        with open(filename, 'rb') as f:
            if f.read(1):  # Проверяем, есть ли хоть один байт
                f.seek(0)
                # Файл не пустой, предлагаем использовать существующие данные
                if not input_numbers_to_file(filename, require_input=False):
                    return
            else:
                # Файл пустой, запрашиваем ввод
                print("Файл существует, но пуст. Требуется ввод данных.")
                if not input_numbers_to_file(filename, require_input=True):
                    return
    
    # Шаг 1: Показ исходных данных
    print("\n" + "-"*40)
    print("ИСХОДНЫЕ ДАННЫЕ:")
    print("-"*40)
    original_count = print_file_contents(filename, "До сортировки")
    
    if original_count <= 1:
        print("\n✓ Файл уже отсортирован (содержит 0 или 1 элемент).")
        return
    
    # Шаг 2: Сортировка пузырьком (без загрузки файла в память)
    print("\nНачата сортировка методом пузырька...")
    
    # Получаем размер файла в элементах
    file_size = os.path.getsize(filename)
    element_count = file_size // 4
    
    try:
        # Внешний цикл пузырьковой сортировки
        for i in range(element_count - 1):
            swapped = False
            
            # Открываем файл для чтения и записи
            with open(filename, 'r+b') as f:
                # Внутренний цикл - проход по файлу
                for j in range(element_count - i - 1):
                    # Позиционируемся на текущий элемент
                    f.seek(j * 4)
                    data1 = f.read(4)
                    num1 = struct.unpack('i', data1)[0]
                    
                    # Читаем следующий элемент
                    data2 = f.read(4)
                    num2 = struct.unpack('i', data2)[0]
                    
                    # Если нужно, меняем местами
                    if num1 > num2:
                        # Возвращаемся назад и записываем в обратном порядке
                        f.seek(j * 4)
                        f.write(data2)
                        f.write(data1)
                        swapped = True
            
            # Оптимизация: если не было перестановок, массив отсортирован
            if not swapped:
                print(f"Сортировка завершена досрочно на итерации {i+1}")
                break
            
            # Вывод прогресса для больших файлов
            if element_count > 20 and (i + 1) % 5 == 0:
                print(f"  Прогресс: итерация {i + 1}/{element_count - 1}")
        
        print("✓ Сортировка завершена успешно!")
        
        # Шаг 3: Показ результата
        print("\n" + "-"*40)
        print("РЕЗУЛЬТАТ:")
        print("-"*40)
        print_file_contents(filename, "После сортировки")
        
    except Exception as e:
        print(f"✗ Ошибка при сортировке: {e}")

def main():
    """Главная функция программы"""
    filename = "binary_numbers.bin"
    
    print("\n" + "="*60)
    print("Лабораторная работа №15 'Бинарные файлы'")
    print("="*60)
    print("Варианты:")
    print("  1. Удалить все нулевые элементы")
    print("  2. После каждого числа, кратного трём, добавить его удвоенное значение")
    print("  3. Сортировка методом пузырька (из л/р 11)")
    print("="*60)
    print(f"Рабочий файл: {filename}")
    print("="*60)
    
    # Проверяем, существует ли файл с данными
    if os.path.exists(filename):
        try:
            with open(filename, 'rb') as f:
                if f.read(1):
                    f.seek(0)
                    print(f"\nФайл '{filename}' уже существует и содержит данные.")
                    print("При выполнении заданий будет предложено использовать существующие данные.")
        except:
            pass
    
    # Создаем тестовый файл для демонстрации (только если файл не существует)
    if not os.path.exists(filename):
        demo_numbers = [3, 0, 7, -6, 0, 12, 9, 0, -3, 15]
        print("\nДля тестирования можно использовать демонстрационные данные:")
        print(f"  {demo_numbers}")
        print("\nВведите эти числа при запросе ввода данных.")
    
    print("\nОСОБЕННОСТИ РЕАЛИЗАЦИИ:")
    print("  • Файл НИКОГДА не загружается целиком в память")
    print("  • Обработка выполняется ПОЭЛЕМЕНТНО")
    print("  • Используются временные файлы для модификаций")
    print("  • Если файл уже содержит данные, можно использовать их")
    print("="*60)
    
    while True:
        print_menu()
        
        try:
            choice = input("\nВыберите задание (1-5): ").strip()
            
            if choice == '1':
                task1_delete_zeros(filename)
            elif choice == '2':
                task2_insert_doubled_after_multiples_of_three(filename)
            elif choice == '3':
                task3_bubble_sort(filename)
            elif choice == '4':
                count = print_file_contents(filename, "Текущее содержимое файла")
                if count == 0:
                    print("\nФайл пуст или не существует.")
            elif choice == '5':
                print("\n" + "="*60)
                print("Выход из программы. До свидания!")
                print("="*60)
                break
            else:
                print("Ошибка: выберите число от 1 до 5!")
                
        except KeyboardInterrupt:
            print("\n\nПрограмма прервана пользователем.")
            break
        except Exception as e:
            print(f"\nНеожиданная ошибка: {e}")

if __name__ == "__main__":
    main()