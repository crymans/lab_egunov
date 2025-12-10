#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import struct
import os
import sys

def write_numbers_to_file(filename):
    """Запись чисел в файл (если файл существует - перезаписывать)"""
    print(f"\nВвод чисел для файла '{filename}'")
    print("Вводите целые числа по одному, 'end' для завершения:")
    
    numbers = []
    while True:
        value = input("Число: ").strip()
        if value.lower() == 'end':
            break
        try:
            numbers.append(int(value))
        except ValueError:
            print("Ошибка! Введите целое число или 'end'")
    
    # Запись в бинарный файл
    with open(filename, 'wb') as f:
        for num in numbers:
            # 32-битное целое число (4 байта)
            f.write(struct.pack('i', num))
    
    print(f"Записано {len(numbers)} чисел в файл '{filename}'")
    return numbers

def read_numbers_from_file(filename):
    """Чтение чисел из файла"""
    if not os.path.exists(filename):
        print(f"Файл '{filename}' не существует!")
        return []
    
    numbers = []
    with open(filename, 'rb') as f:
        while True:
            data = f.read(4)  # 4 байта для 32-битного int
            if not data:
                break
            if len(data) == 4:
                numbers.append(struct.unpack('i', data)[0])
    
    return numbers

def print_numbers(numbers, title="Содержимое файла"):
    """Вывод чисел на экран"""
    print(f"\n{title}:")
    if not numbers:
        print("Файл пуст")
        return
    
    for i, num in enumerate(numbers, 1):
        print(f"{i:3}: {num:10}")
    print(f"Всего: {len(numbers)} чисел")

def program1():
    """Программа 1: Удалить все нулевые элементы за один проход"""
    print("="*50)
    print("ПРОГРАММА 1: Удаление нулевых элементов")
    print("="*50)
    
    filename = input("Введите имя файла: ").strip()
    if not filename:
        filename = "data1.bin"
    
    # Ввод чисел
    initial_numbers = write_numbers_to_file(filename)
    if not initial_numbers:
        print("Файл пуст, операция не требуется")
        return
    
    # Удаление нулевых элементов за один проход
    # Считываем исходный файл и записываем только ненулевые элементы во временный файл
    temp_file = "temp.bin"
    
    count_removed = 0
    with open(filename, 'rb') as src, open(temp_file, 'wb') as dst:
        while True:
            data = src.read(4)
            if not data:
                break
            
            num = struct.unpack('i', data)[0]
            if num != 0:  # Сохраняем только ненулевые
                dst.write(data)
            else:
                count_removed += 1
    
    # Заменяем исходный файл временным
    os.replace(temp_file, filename)
    
    # Чтение и вывод результата
    result_numbers = read_numbers_from_file(filename)
    
    print(f"\nУдалено нулевых элементов: {count_removed}")
    print_numbers(initial_numbers, "Исходные числа")
    print_numbers(result_numbers, "Результат после удаления нулей")

def program2():
    """Программа 2: После каждого числа, кратного трём, добавить его удвоенное значение"""
    print("="*50)
    print("ПРОГРАММА 2: Добавление удвоенных значений после чисел, кратных трём")
    print("="*50)
    
    filename = input("Введите имя файла: ").strip()
    if not filename:
        filename = "data2.bin"
    
    # Ввод чисел
    initial_numbers = write_numbers_to_file(filename)
    if not initial_numbers:
        print("Файл пуст, операция не требуется")
        return
    
    # Первый проход: подсчет количества чисел, кратных трём
    count_multiples = 0
    with open(filename, 'rb') as f:
        while True:
            data = f.read(4)
            if not data:
                break
            num = struct.unpack('i', data)[0]
            if num != 0 and num % 3 == 0:  # Ноль не считается кратным трём
                count_multiples += 1
    
    # Второй проход: создание нового файла с добавлением удвоенных значений
    temp_file = "temp.bin"
    
    with open(filename, 'rb') as src, open(temp_file, 'wb') as dst:
        while True:
            data = src.read(4)
            if not data:
                break
            
            num = struct.unpack('i', data)[0]
            # Записываем исходное число
            dst.write(data)
            
            # Если число кратно трём и не равно 0, добавляем его удвоенное значение
            if num != 0 and num % 3 == 0:
                doubled = num * 2
                dst.write(struct.pack('i', doubled))
    
    # Заменяем исходный файл временным
    os.replace(temp_file, filename)
    
    # Чтение и вывод результата
    result_numbers = read_numbers_from_file(filename)
    
    print(f"\nДобавлено удвоенных значений: {count_multiples}")
    print_numbers(initial_numbers, "Исходные числа")
    print_numbers(result_numbers, "Результат после добавления")

def program3():
    """Программа 3: Сортировка пузырьком с флагом"""
    print("="*50)
    print("ПРОГРАММА 3: Сортировка пузырьком с флагом")
    print("="*50)
    
    filename = input("Введите имя файла: ").strip()
    if not filename:
        filename = "data3.bin"
    
    # Ввод чисел
    initial_numbers = write_numbers_to_file(filename)
    if not initial_numbers:
        print("Файл пуст, сортировка не требуется")
        return
    
    # Считываем числа из файла в память для сортировки
    # (это необходимо для реализации алгоритма пузырька)
    numbers = read_numbers_from_file(filename)
    
    # Сортировка пузырьком с флагом
    n = len(numbers)
    swapped = True
    passes = 0
    
    while swapped:
        swapped = False
        passes += 1
        
        for i in range(n - 1):
            if numbers[i] > numbers[i + 1]:
                # Обмен элементов
                numbers[i], numbers[i + 1] = numbers[i + 1], numbers[i]
                swapped = True
        
        # Оптимизация: уменьшаем диапазон прохода,
        # так как последний элемент уже на своём месте
        n -= 1
    
    # Записываем отсортированные числа обратно в файл
    with open(filename, 'wb') as f:
        for num in numbers:
            f.write(struct.pack('i', num))
    
    print(f"\nСортировка завершена за {passes} проходов")
    print_numbers(initial_numbers, "Исходные числа (несортированные)")
    print_numbers(numbers, "Результат после сортировки")

def main():
    """Главное меню"""
    while True:
        print("\n" + "="*50)
        print("РАБОТА С БИНАРНЫМИ ФАЙЛАМИ ЦЕЛЫХ ЧИСЕЛ")
        print("="*50)
        print("1. Удалить все нулевые элементы (за один проход)")
        print("2. Добавить удвоенное значение после чисел, кратных трём")
        print("3. Сортировка пузырьком с флагом")
        print("0. Выход")
        print("="*50)
        
        choice = input("Выберите программу (0-3): ").strip()
        
        if choice == '0':
            print("Выход из программы...")
            break
        elif choice == '1':
            try:
                program1()
            except Exception as e:
                print(f"Ошибка в программе 1: {e}")
        elif choice == '2':
            try:
                program2()
            except Exception as e:
                print(f"Ошибка в программе 2: {e}")
        elif choice == '3':
            try:
                program3()
            except Exception as e:
                print(f"Ошибка в программе 3: {e}")
        else:
            print("Неверный выбор!")
        
        input("\nНажмите Enter для продолжения...")

if __name__ == "__main__":
    main()