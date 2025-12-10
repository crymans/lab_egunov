#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import struct
import os
import sys

# Структура пользователя (28 байт)
# id (int, 4 байта), name (строка 20 символов, 20 байт), age (int, 4 байта)
RECORD_FORMAT = 'i20si'
RECORD_SIZE = struct.calcsize(RECORD_FORMAT)

current_file = None

def clear_screen():
    """Очистка экрана"""
    os.system('cls' if os.name == 'nt' else 'clear')

def wait():
    """Ожидание нажатия Enter"""
    input("\nНажмите Enter для продолжения...")

def select_file():
    """Выбор файла"""
    global current_file
    print("1. Ввести путь\n2. Использовать users.db")
    choice = input("Выбор: ")
    current_file = input("Путь: ") if choice == '1' else "users.db"
    print(f"Файл: {current_file}")

def init_db():
    """Инициализация БД"""
    if not current_file:
        print("Сначала выберите файл!")
        return
    
    try:
        n = int(input("Количество записей: "))
        if n <= 0:
            print("Число должно быть положительным!")
            return
        
        with open(current_file, 'wb') as f:
            for i in range(1, n + 1):
                print(f"\nЗапись {i}:")
                user_id = i
                name = input("Имя: ").strip()[:20]
                age = int(input("Возраст: "))
                
                # Упаковка данных
                name_bytes = name.ljust(20).encode('utf-8')
                record = struct.pack(RECORD_FORMAT, user_id, name_bytes, age)
                f.write(record)
        
        print(f"Создано {n} записей")
    except ValueError:
        print("Ошибка ввода!")

def display_db():
    """Показать все записи"""
    if not current_file or not os.path.exists(current_file):
        print("Файл не существует!")
        return
    
    try:
        with open(current_file, 'rb') as f:
            print("\n" + "="*40)
            print(f"{'ID':<5} {'Имя':<20} {'Возраст':<7}")
            print("="*40)
            
            count = 0
            while True:
                data = f.read(RECORD_SIZE)
                if not data:
                    break
                
                if len(data) < RECORD_SIZE:
                    break
                
                user_id, name_bytes, age = struct.unpack(RECORD_FORMAT, data)
                name = name_bytes.decode('utf-8').rstrip()
                print(f"{user_id:<5} {name:<20} {age:<7}")
                count += 1
            
            print("="*40)
            print(f"Всего: {count}")
    except:
        print("Ошибка чтения!")

def get_record_count():
    """Получить количество записей"""
    if not os.path.exists(current_file):
        return 0
    return os.path.getsize(current_file) // RECORD_SIZE

def insert_record():
    """Вставить запись"""
    if not current_file:
        print("Сначала выберите файл!")
        return
    
    try:
        count = get_record_count()
        pos = int(input(f"Позиция (1-{count+1}): "))
        if not 1 <= pos <= count + 1:
            print("Неверная позиция!")
            return
        
        print("\nНовая запись:")
        user_id = count + 1
        name = input("Имя: ").strip()[:20]
        age = int(input("Возраст: "))
        
        # Подготовка записи
        name_bytes = name.ljust(20).encode('utf-8')
        new_record = struct.pack(RECORD_FORMAT, user_id, name_bytes, age)
        
        # Вставка
        if pos == count + 1:
            with open(current_file, 'ab') as f:
                f.write(new_record)
        else:
            with open(current_file, 'r+b') as f:
                f.seek((pos - 1) * RECORD_SIZE)
                rest = f.read()
                f.seek((pos - 1) * RECORD_SIZE)
                f.write(new_record)
                if rest:
                    f.write(rest)
        
        print(f"Запись добавлена на позицию {pos}")
    except ValueError:
        print("Ошибка ввода!")
    except:
        print("Ошибка при вставке!")

def delete_record():
    """Удалить запись"""
    if not current_file or not os.path.exists(current_file):
        print("Файл не существует!")
        return
    
    try:
        count = get_record_count()
        if count == 0:
            print("База пуста!")
            return
        
        pos = int(input(f"Позиция для удаления (1-{count}): "))
        if not 1 <= pos <= count:
            print("Неверная позиция!")
            return
        
        with open(current_file, 'r+b') as f:
            # Пропускаем записи до удаляемой
            f.seek(pos * RECORD_SIZE)
            rest = f.read()
            
            # Перезаписываем
            f.seek((pos - 1) * RECORD_SIZE)
            if rest:
                f.write(rest)
            
            # Обрезаем файл
            f.truncate(count * RECORD_SIZE - RECORD_SIZE)
        
        print(f"Запись {pos} удалена")
    except ValueError:
        print("Ошибка ввода!")
    except:
        print("Ошибка при удалении!")

def search_records(search_type):
    """Универсальная функция поиска (1 или 2 поля)"""
    if not current_file or not os.path.exists(current_file):
        print("Файл не существует!")
        return
    
    print(f"\nПоиск по {search_type} полю(ям):")
    
    # Сбор критериев поиска
    criteria = []
    
    print("1. По имени")
    print("2. По возрасту")
    
    for i in range(search_type):
        choice = input(f"Критерий {i+1} (1-2): ")
        if choice == '1':
            value = input("Имя: ").strip().lower()
            criteria.append(('name', value))
        elif choice == '2':
            try:
                value = int(input("Возраст: "))
                criteria.append(('age', value))
            except ValueError:
                print("Ошибка ввода возраста!")
                return
        else:
            print("Неверный выбор!")
            return
    
    # Поиск
    try:
        with open(current_file, 'rb') as f:
            found = False
            
            while True:
                data = f.read(RECORD_SIZE)
                if not data:
                    break
                
                user_id, name_bytes, age = struct.unpack(RECORD_FORMAT, data)
                name = name_bytes.decode('utf-8').rstrip().lower()
                
                # Проверка всех критериев
                match_all = True
                for field, value in criteria:
                    if field == 'name':
                        if value not in name:  # Частичное совпадение
                            match_all = False
                            break
                    elif field == 'age':
                        if age != value:
                            match_all = False
                            break
                
                if match_all:
                    if not found:
                        print("\n" + "="*40)
                        print(f"{'ID':<5} {'Имя':<20} {'Возраст':<7}")
                        print("="*40)
                        found = True
                    
                    print(f"{user_id:<5} {name.title():<20} {age:<7}")
            
            print("="*40 if found else "")
            print("Найдено" if found else "Ничего не найдено")
    except:
        print("Ошибка поиска!")

def main():
    """Главное меню"""
    while True:
        try:
            clear_screen()
            print("="*40)
            print("БАЗА ДАННЫХ: ПОЛЬЗОВАТЕЛИ")
            print("="*40)
            print(f"Файл: {current_file if current_file else 'не выбран'}")
            print("="*40)
            print("1. Выбрать файл")
            print("2. Создать БД")
            print("3. Показать все")
            print("4. Добавить запись")
            print("5. Удалить запись")
            print("6. Поиск по 1 полю")
            print("7. Поиск по 2 полям")
            print("0. Выход")
            print("="*40)
            
            choice = input("Выбор: ")
            
            if choice == '0':
                print("Выход...")
                break
            elif choice == '1':
                select_file()
            elif choice == '2':
                init_db()
            elif choice == '3':
                display_db()
            elif choice == '4':
                insert_record()
            elif choice == '5':
                delete_record()
            elif choice == '6':
                search_records(1)
            elif choice == '7':
                search_records(2)
            else:
                print("Неверный выбор!")
            
            wait()
        except Exception as e:
            print(f"\nКритическая ошибка: {e}")
            print("Программа будет перезапущена через 3 секунды...")
            import time
            time.sleep(3)

if __name__ == "__main__":
    main()