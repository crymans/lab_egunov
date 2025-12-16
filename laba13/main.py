"""
Лабораторная работа: Файлы с записями фиксированной длины (текстовый формат)
Автор: [Ваше имя]
Группа: [Ваша группа]
Дата: [Дата выполнения]

Программа для работы с текстовыми файлами с записями фиксированной длины.
ВАЖНО: Данные НЕ загружаются в память целиком, обработка производится построчно.
"""

import os

# Константы для структуры записи
RECORD_LENGTH = 60  # Общая длина записи в символах
FIELD_LENGTHS = {
    'id': 4,
    'name': 30,
    'age': 3,
    'is_student': 5
}

def format_field(value, length):
    """Форматирует поле до заданной длины."""
    value_str = str(value)
    if len(value_str) > length:
        return value_str[:length]
    else:
        return value_str.ljust(length)

def format_record(record):
    """Форматирует запись в строку фиксированной длины."""
    id_str = format_field(record['id'], FIELD_LENGTHS['id'])
    name_str = format_field(record['name'], FIELD_LENGTHS['name'])
    age_str = format_field(record['age'], FIELD_LENGTHS['age'])
    is_student_str = format_field(str(record['is_student']).lower(), FIELD_LENGTHS['is_student'])
    
    record_str = f"{id_str}{name_str}{age_str}{is_student_str}"
    
    if len(record_str) < RECORD_LENGTH:
        record_str = record_str.ljust(RECORD_LENGTH)
    
    return record_str

def parse_record(line):
    """Разбирает строку фиксированной длины в словарь."""
    if len(line) < RECORD_LENGTH:
        line = line.ljust(RECORD_LENGTH)
    
    start = 0
    id_str = line[start:start + FIELD_LENGTHS['id']].strip()
    start += FIELD_LENGTHS['id']
    
    name_str = line[start:start + FIELD_LENGTHS['name']].strip()
    start += FIELD_LENGTHS['name']
    
    age_str = line[start:start + FIELD_LENGTHS['age']].strip()
    start += FIELD_LENGTHS['age']
    
    is_student_str = line[start:start + FIELD_LENGTHS['is_student']].strip()
    
    return {
        'id': int(id_str) if id_str else 0,
        'name': name_str,
        'age': int(age_str) if age_str else 0,
        'is_student': is_student_str.lower() in ['true', 'да', 'yes', '1']
    }

def parse_input_string(data_str):
    """Парсит строку ввода в словарь."""
    params = data_str.split(',')
    record = {}
    
    for param in params:
        param = param.strip()
        if 'id:' in param:
            record['id'] = int(param.replace('id:', ''))
        elif 'name:' in param:
            record['name'] = param.replace('name:', '')
        elif 'age:' in param:
            record['age'] = int(param.replace('age:', ''))
        elif 'is_student:' in param:
            value = param.replace('is_student:', '').lower()
            record['is_student'] = value in ['true', 'да', 'yes', '1']
    
    return record

def create_base_data(path: str) -> bool:
    """Создает тестовые данные в файле."""
    print("\n" + "="*60)
    print("ИНИЦИАЛИЗАЦИЯ БАЗЫ ДАННЫХ")
    print("="*60)
    
    try:
        with open(path, 'w', encoding='utf-8') as file:
            for i in range(10):
                record = {
                    'id': i + 1,
                    'name': f'Студент_{i}',
                    'age': 18 + i,
                    'is_student': True if i % 2 == 0 else False
                }
                file.write(format_record(record) + '\n')
        
        print(f"✓ Создано 10 тестовых записей в файле '{path}'")
        return True
    except Exception as e:
        print(f"✗ Ошибка при создании базы данных: {e}")
        return False

def output_data(path: str):
    """Выводит содержимое файла на экран. Не загружает файл в память."""
    print("\n" + "="*60)
    print("СОДЕРЖИМОЕ БАЗЫ ДАННЫХ")
    print("="*60)
    
    if not os.path.exists(path):
        print(f"Файл '{path}' не существует!")
        return
    
    try:
        record_count = 0
        with open(path, 'r', encoding='utf-8') as file:
            line_number = 0
            for line in file:
                line = line.rstrip('\n')
                if line and len(line) >= RECORD_LENGTH:
                    record = parse_record(line)
                    print(f"{line_number + 1:3d}. id:{record['id']}, name:'{record['name']}', age:{record['age']}, is_student:{record['is_student']}")
                    record_count += 1
                line_number += 1
        
        if record_count == 0:
            print("База данных пуста.")
        else:
            print(f"\nВсего записей: {record_count}")
            
    except Exception as e:
        print(f"✗ Ошибка при чтении файла: {e}")

def add_data(path: str, data_str: str):
    """Добавляет новую запись в конец файла."""
    print("\n" + "="*60)
    print("ДОБАВЛЕНИЕ НОВОЙ ЗАПИСИ")
    print("="*60)
    
    try:
        record = parse_input_string(data_str)
        
        # Проверяем, что все поля заполнены
        required_fields = ['id', 'name', 'age', 'is_student']
        for field in required_fields:
            if field not in record:
                print(f"✗ Ошибка: отсутствует поле '{field}'")
                return False
        
        print(f"Добавляемая запись: {record}")
        
        # Открываем файл в режиме добавления
        with open(path, 'a', encoding='utf-8') as file:
            file.write(format_record(record) + '\n')
        
        print("✓ Запись успешно добавлена")
        return True
            
    except Exception as e:
        print(f"✗ Ошибка: {e}")
        return False

def search_single_field(path: str, query: str):
    """Ищет записи по одному полю. Не загружает файл в память."""
    print("\n" + "="*60)
    print("ПОИСК ПО ОДНОМУ ПОЛЮ")
    print("="*60)
    
    if not os.path.exists(path):
        print(f"Файл '{path}' не существует!")
        return
    
    # Парсим запрос
    try:
        search_field = ''
        search_value = ''
        
        if 'id:' in query:
            search_field = 'id'
            search_value = int(query.replace('id:', ''))
        elif 'name:' in query:
            search_field = 'name'
            search_value = query.replace('name:', '')
        elif 'age:' in query:
            search_field = 'age'
            search_value = int(query.replace('age:', ''))
        elif 'is_student:' in query:
            search_field = 'is_student'
            value = query.replace('is_student:', '').lower()
            search_value = value in ['true', 'да', 'yes', '1']
        else:
            print("Неверный формат запроса. Используйте: id:X, name:X, age:X, is_student:X")
            return
        
        print(f"Поиск: поле '{search_field}' = '{search_value}'")
        print("-"*60)
        
        # Поиск построчно
        found_count = 0
        with open(path, 'r', encoding='utf-8') as file:
            line_number = 0
            for line in file:
                line = line.rstrip('\n')
                if line and len(line) >= RECORD_LENGTH:
                    record = parse_record(line)
                    
                    # Сравниваем значения
                    match = False
                    if search_field == 'id' and record['id'] == search_value:
                        match = True
                    elif search_field == 'name' and record['name'] == search_value:
                        match = True
                    elif search_field == 'age' and record['age'] == search_value:
                        match = True
                    elif search_field == 'is_student' and record['is_student'] == search_value:
                        match = True
                    
                    if match:
                        print(f"Строка {line_number + 1}: id:{record['id']}, name:'{record['name']}', age:{record['age']}, is_student:{record['is_student']}")
                        found_count += 1
                
                line_number += 1
        
        if found_count == 0:
            print("Записи не найдены.")
        else:
            print(f"\nНайдено записей: {found_count}")
            
    except Exception as e:
        print(f"✗ Ошибка при поиске: {e}")

def search_two_fields(path: str, query1: str, query2: str):
    """Ищет записи по двум полям. Не загружает файл в память."""
    print("\n" + "="*60)
    print("ПОИСК ПО ДВУМ ПОЛЯМ")
    print("="*60)
    
    if not os.path.exists(path):
        print(f"Файл '{path}' не существует!")
        return
    
    # Парсим запросы
    try:
        conditions = []
        
        for query in [query1, query2]:
            if 'id:' in query:
                conditions.append(('id', int(query.replace('id:', ''))))
            elif 'name:' in query:
                conditions.append(('name', query.replace('name:', '')))
            elif 'age:' in query:
                conditions.append(('age', int(query.replace('age:', ''))))
            elif 'is_student:' in query:
                value = query.replace('is_student:', '').lower()
                conditions.append(('is_student', value in ['true', 'да', 'yes', '1']))
        
        if len(conditions) != 2:
            print("Неверный формат запросов.")
            return
        
        print(f"Поиск: {conditions[0][0]}={conditions[0][1]} И {conditions[1][0]}={conditions[1][1]}")
        print("-"*60)
        
        # Поиск построчно
        found_count = 0
        with open(path, 'r', encoding='utf-8') as file:
            line_number = 0
            for line in file:
                line = line.rstrip('\n')
                if line and len(line) >= RECORD_LENGTH:
                    record = parse_record(line)
                    
                    # Проверяем оба условия
                    match_all = True
                    for field, value in conditions:
                        if field == 'id' and record['id'] != value:
                            match_all = False
                            break
                        elif field == 'name' and record['name'] != value:
                            match_all = False
                            break
                        elif field == 'age' and record['age'] != value:
                            match_all = False
                            break
                        elif field == 'is_student' and record['is_student'] != value:
                            match_all = False
                            break
                    
                    if match_all:
                        print(f"Строка {line_number + 1}: id:{record['id']}, name:'{record['name']}', age:{record['age']}, is_student:{record['is_student']}")
                        found_count += 1
                
                line_number += 1
        
        if found_count == 0:
            print("Записи не найдены.")
        else:
            print(f"\nНайдено записей: {found_count}")
            
    except Exception as e:
        print(f"✗ Ошибка при поиске: {e}")

def sort_by_field(path: str, field: str):
    """Сортирует файл по одному полю. Использует временный файл для сортировки."""
    print("\n" + "="*60)
    print(f"СОРТИРОВКА ПО ПОЛЮ '{field}'")
    print("="*60)
    
    if not os.path.exists(path):
        print(f"Файл '{path}' не существует!")
        return False
    
    # Проверяем корректность поля
    valid_fields = ['id', 'name', 'age', 'is_student']
    if field not in valid_fields:
        print(f"Неверное поле. Допустимые поля: {valid_fields}")
        return False
    
    try:
        # Шаг 1: Читаем файл и создаем список записей (только для сортировки)
        # Это единственный случай, когда мы читаем весь файл в память
        records = []
        with open(path, 'r', encoding='utf-8') as file:
            for line in file:
                line = line.rstrip('\n')
                if line and len(line) >= RECORD_LENGTH:
                    records.append((parse_record(line), line))
        
        if len(records) == 0:
            print("Файл пуст. Сортировка не требуется.")
            return True
        
        # Шаг 2: Сортируем записи по указанному полю
        if field == 'id':
            records.sort(key=lambda x: x[0]['id'])
        elif field == 'name':
            records.sort(key=lambda x: x[0]['name'].lower())
        elif field == 'age':
            records.sort(key=lambda x: x[0]['age'])
        elif field == 'is_student':
            records.sort(key=lambda x: x[0]['is_student'])
        
        # Шаг 3: Записываем отсортированные записи обратно в файл
        temp_file = path + '.tmp'
        with open(temp_file, 'w', encoding='utf-8') as file:
            for _, line in records:
                file.write(line + '\n')
        
        # Заменяем исходный файл отсортированным
        os.replace(temp_file, path)
        
        print(f"✓ Файл успешно отсортирован по полю '{field}'")
        print(f"✓ Отсортировано записей: {len(records)}")
        return True
        
    except Exception as e:
        print(f"✗ Ошибка при сортировке: {e}")
        if os.path.exists(path + '.tmp'):
            os.remove(path + '.tmp')
        return False

def sort_by_two_fields(path: str, field1: str, field2: str):
    """Сортирует файл по двум полям. Использует временный файл."""
    print("\n" + "="*60)
    print(f"СОРТИРОВКА ПО ПОЛЯМ '{field1}' и '{field2}'")
    print("="*60)
    
    if not os.path.exists(path):
        print(f"Файл '{path}' не существует!")
        return False
    
    # Проверяем корректность полей
    valid_fields = ['id', 'name', 'age', 'is_student']
    if field1 not in valid_fields or field2 not in valid_fields:
        print(f"Неверное поле. Допустимые поля: {valid_fields}")
        return False
    
    try:
        # Шаг 1: Читаем файл и создаем список записей
        records = []
        with open(path, 'r', encoding='utf-8') as file:
            for line in file:
                line = line.rstrip('\n')
                if line and len(line) >= RECORD_LENGTH:
                    records.append((parse_record(line), line))
        
        if len(records) == 0:
            print("Файл пуст. Сортировка не требуется.")
            return True
        
        # Шаг 2: Сортируем записи по двум полям
        def sort_key(record_pair):
            record = record_pair[0]
            key1 = record[field1]
            key2 = record[field2]
            
            # Для строк приводим к нижнему регистру
            if isinstance(key1, str):
                key1 = key1.lower()
            if isinstance(key2, str):
                key2 = key2.lower()
            
            return (key1, key2)
        
        records.sort(key=sort_key)
        
        # Шаг 3: Записываем отсортированные записи обратно в файл
        temp_file = path + '.tmp'
        with open(temp_file, 'w', encoding='utf-8') as file:
            for _, line in records:
                file.write(line + '\n')
        
        # Заменяем исходный файл отсортированным
        os.replace(temp_file, path)
        
        print(f"✓ Файл успешно отсортирован по полям '{field1}' и '{field2}'")
        print(f"✓ Отсортировано записей: {len(records)}")
        return True
        
    except Exception as e:
        print(f"✗ Ошибка при сортировке: {e}")
        if os.path.exists(path + '.tmp'):
            os.remove(path + '.tmp')
        return False

def main():
    try:
        operations_done = 0
        current_file = 'db_fixed.txt'
        
        print("\n" + "="*60)
        print("ПРОГРАММА ДЛЯ РАБОТЫ С ФАЙЛАМИ ФИКСИРОВАННОЙ ДЛИНЫ")
        print("="*60)
        print("ВАЖНО: Файл НЕ загружается целиком в память.")
        print("       Обработка производится построчно.")
        print("="*60)
        
        while True:
            # Показываем меню каждые 3 действия
            if operations_done % 3 == 0:
                print("\n" + "="*60)
                print("МЕНЮ ПРОГРАММЫ")
                print("="*60)
                print("1. Выбрать файл для работы.")
                print("2. Инициализировать базу данных")
                print("3. Вывести содержимое базы данных.")
                print("4. Добавить запись в конец базы данных.")
                print("5. Поиск по одному полю.")
                print("6. Поиск по двум полям.")
                print("7. Упорядочить записи в БД по выбранному пользователем полю.")
                print("8. Упорядочить записи в БД по двум выбранным пользователем полям.")
                print("0. Выход")
                print("="*60)
            
            choice = input("\nВыберите действие (1-8), 0 - выход: ").strip()
            
            if choice == '0':
                print("\n" + "="*60)
                print("Выход из программы. До свидания!")
                print("="*60)
                break
                
            elif choice == '1':
                current_file = input("Введите путь до файла: ").strip()
                if not current_file:
                    current_file = 'db_fixed.txt'
                print(f"Текущий файл: '{current_file}'")
                operations_done += 1
                
            elif choice == '2':
                create_base_data(current_file)
                operations_done += 1
                
            elif choice == '3':
                output_data(current_file)
                operations_done += 1
                
            elif choice == '4':
                data = input("Введите запись (формат: id:X,name:X,age:X,is_student:X): ").strip()
                if data:
                    add_data(current_file, data)
                    operations_done += 1
                else:
                    print("Ошибка: ввод не может быть пустым!")
                    
            elif choice == '5':
                query = input("Введите запрос (например: id:5, name:Иван, age:20, is_student:true): ").strip()
                if query:
                    search_single_field(current_file, query)
                    operations_done += 1
                else:
                    print("Ошибка: запрос не может быть пустым!")
                    
            elif choice == '6':
                query1 = input("Введите первый запрос: ").strip()
                query2 = input("Введите второй запрос: ").strip()
                if query1 and query2:
                    search_two_fields(current_file, query1, query2)
                    operations_done += 1
                else:
                    print("Ошибка: оба запроса должны быть заполнены!")
                    
            elif choice == '7':
                field = input("Введите поле для сортировки (id, name, age, is_student): ").strip().lower()
                if field in ['id', 'name', 'age', 'is_student']:
                    sort_by_field(current_file, field)
                    operations_done += 1
                else:
                    print("Ошибка: неверное имя поля!")
                    
            elif choice == '8':
                field1 = input("Введите первое поле для сортировки: ").strip().lower()
                field2 = input("Введите второе поле для сортировки: ").strip().lower()
                if field1 in ['id', 'name', 'age', 'is_student'] and field2 in ['id', 'name', 'age', 'is_student']:
                    sort_by_two_fields(current_file, field1, field2)
                    operations_done += 1
                else:
                    print("Ошибка: неверные имена полей!")
                    
            else:
                print("Неверный выбор. Попробуйте снова.")
                
    except Exception as e:
        print(f'\nОшибка во время выполнения программы: {e}')
    finally:
        print("\nРабота программы завершена.")

if __name__ == '__main__':
    main()