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
    """Инициализация БД (создание новых записей, старые данные удаляются)"""
    if not current_file:
        print("Сначала выберите файл!")
        return
    
    try:
        n = int(input("Количество записей: "))
        if n <= 0:
            print("Число должно быть положительным!")
            return
        
        # Открываем файл для записи (перезаписываем)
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
        
        print(f"\n✓ Создано {n} записей в файле '{current_file}'")
    except ValueError:
        print("Ошибка ввода!")
    except Exception as e:
        print(f"Ошибка: {e}")

def display_db():
    """Показать все записи (не загружает файл в память)"""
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
                if not data or len(data) < RECORD_SIZE:
                    break
                
                user_id, name_bytes, age = struct.unpack(RECORD_FORMAT, data)
                name = name_bytes.decode('utf-8').rstrip()
                print(f"{user_id:<5} {name:<20} {age:<7}")
                count += 1
            
            print("="*40)
            if count == 0:
                print("База данных пуста.")
            else:
                print(f"Всего записей: {count}")
    except Exception as e:
        print(f"Ошибка чтения: {e}")

def get_record_count():
    """Получить количество записей (не загружает файл в память)"""
    if not os.path.exists(current_file):
        return 0
    try:
        file_size = os.path.getsize(current_file)
        return file_size // RECORD_SIZE
    except:
        return 0

def insert_record():
    """Вставить запись (использует временный файл, не загружает данные в память)"""
    if not current_file:
        print("Сначала выберите файл!")
        return
    
    if not os.path.exists(current_file):
        print("Файл не существует! Сначала создайте БД.")
        return
    
    try:
        count = get_record_count()
        pos = int(input(f"Позиция для вставки (1-{count+1}): "))
        if not 1 <= pos <= count + 1:
            print("Неверная позиция!")
            return
        
        print("\nНовая запись:")
        # Для ID можно использовать максимальный существующий + 1
        max_id = 0
        if count > 0:
            # Находим максимальный ID в существующих записях
            with open(current_file, 'rb') as f:
                while True:
                    data = f.read(RECORD_SIZE)
                    if not data or len(data) < RECORD_SIZE:
                        break
                    user_id, _, _ = struct.unpack(RECORD_FORMAT, data)
                    if user_id > max_id:
                        max_id = user_id
        
        user_id = max_id + 1
        name = input("Имя: ").strip()[:20]
        age = int(input("Возраст: "))
        
        # Упаковка новой записи
        name_bytes = name.ljust(20).encode('utf-8')
        new_record = struct.pack(RECORD_FORMAT, user_id, name_bytes, age)
        
        # Вставка с использованием временного файла (не загружаем данные в память)
        temp_file = current_file + ".tmp"
        
        try:
            with open(current_file, 'rb') as src, open(temp_file, 'wb') as dst:
                # Копируем записи до позиции вставки
                for i in range(1, pos):
                    data = src.read(RECORD_SIZE)
                    if not data or len(data) < RECORD_SIZE:
                        break
                    dst.write(data)
                
                # Вставляем новую запись
                dst.write(new_record)
                
                # Копируем оставшиеся записи
                while True:
                    data = src.read(RECORD_SIZE)
                    if not data or len(data) < RECORD_SIZE:
                        break
                    dst.write(data)
            
            # Заменяем исходный файл временным
            os.replace(temp_file, current_file)
            
            print(f"\n✓ Запись добавлена на позицию {pos}")
            print(f"✓ ID новой записи: {user_id}")
            
        except Exception as e:
            # Очищаем временный файл в случае ошибки
            if os.path.exists(temp_file):
                os.remove(temp_file)
            raise e
            
    except ValueError:
        print("Ошибка ввода числа!")
    except Exception as e:
        print(f"Ошибка при вставке: {e}")

def delete_record():
    """Удалить запись (использует временный файл, не загружает данные в память)"""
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
        
        # Удаление с использованием временного файла (не загружаем данные в память)
        temp_file = current_file + ".tmp"
        
        try:
            with open(current_file, 'rb') as src, open(temp_file, 'wb') as dst:
                # Копируем записи до удаляемой
                for i in range(1, pos):
                    data = src.read(RECORD_SIZE)
                    if not data or len(data) < RECORD_SIZE:
                        break
                    dst.write(data)
                
                # Пропускаем удаляемую запись
                src.read(RECORD_SIZE)
                
                # Копируем оставшиеся записи
                while True:
                    data = src.read(RECORD_SIZE)
                    if not data or len(data) < RECORD_SIZE:
                        break
                    dst.write(data)
            
            # Заменяем исходный файл временным
            os.replace(temp_file, current_file)
            
            print(f"\n✓ Запись {pos} удалена")
            
        except Exception as e:
            # Очищаем временный файл в случае ошибки
            if os.path.exists(temp_file):
                os.remove(temp_file)
            raise e
            
    except ValueError:
        print("Ошибка ввода числа!")
    except Exception as e:
        print(f"Ошибка при удалении: {e}")

def search_records(search_type):
    """Универсальная функция поиска (1 или 2 поля) - не загружает файл в память"""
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
            value = input("Имя (или часть имени): ").strip().lower()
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
    
    # Поиск (не загружает файл в память, обрабатывает построчно)
    try:
        with open(current_file, 'rb') as f:
            found = False
            
            while True:
                data = f.read(RECORD_SIZE)
                if not data or len(data) < RECORD_SIZE:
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
            
            if found:
                print("="*40)
                print("Поиск завершен.")
            else:
                print("\nНичего не найдено.")
    except Exception as e:
        print(f"Ошибка поиска: {e}")

def get_record_by_position(f, position):
    """Получить запись по позиции (для сортировки)"""
    f.seek(position * RECORD_SIZE)
    data = f.read(RECORD_SIZE)
    if not data or len(data) < RECORD_SIZE:
        return None
    return struct.unpack(RECORD_FORMAT, data)

def bubble_sort_file(filename):
    """Сортировка файла методом пузырька (не загружает файл в память)"""
    if not os.path.exists(filename):
        return False
    
    count = get_record_count()
    if count <= 1:
        print("Файл уже отсортирован (0 или 1 запись).")
        return True
    
    print(f"\nСортировка {count} записей...")
    
    try:
        # Используем алгоритм пузырька с прямым доступом к файлу
        for i in range(count - 1):
            swapped = False
            
            with open(filename, 'r+b') as f:
                for j in range(count - i - 1):
                    # Читаем две соседние записи
                    f.seek(j * RECORD_SIZE)
                    data1 = f.read(RECORD_SIZE)
                    data2 = f.read(RECORD_SIZE)
                    
                    if not data1 or not data2:
                        break
                    
                    id1, name1, age1 = struct.unpack(RECORD_FORMAT, data1)
                    id2, name2, age2 = struct.unpack(RECORD_FORMAT, data2)
                    
                    # Сравниваем по ID (можно изменить на другое поле)
                    if id1 > id2:
                        # Меняем местами
                        f.seek(j * RECORD_SIZE)
                        f.write(data2)
                        f.write(data1)
                        swapped = True
            
            # Если не было перестановок - файл отсортирован
            if not swapped:
                print(f"Сортировка завершена досрочно на итерации {i+1}")
                break
        
        print("✓ Файл успешно отсортирован по ID")
        return True
        
    except Exception as e:
        print(f"✗ Ошибка при сортировке: {e}")
        return False

def main():
    """Главное меню"""
    while True:
        try:
            clear_screen()
            print("="*50)
            print("БАЗА ДАННЫХ: ПОЛЬЗОВАТЕЛИ (БИНАРНЫЙ ФОРМАТ)")
            print("="*50)
            print(f"Файл: {current_file if current_file else 'не выбран'}")
            print("="*50)
            print("ВАЖНО: Файл НЕ загружается целиком в память.")
            print("Все операции выполняются поэлементно.")
            print("="*50)
            print("1. Выбрать файл")
            print("2. Создать БД (перезаписать)")
            print("3. Показать все записи")
            print("4. Добавить запись")
            print("5. Удалить запись")
            print("6. Поиск по 1 полю")
            print("7. Поиск по 2 полям")
            print("8. Сортировать по ID (метод пузырька)")
            print("0. Выход")
            print("="*50)
            
            choice = input("Выбор: ").strip()
            
            if choice == '0':
                print("\nВыход из программы...")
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
            elif choice == '8':
                if current_file and os.path.exists(current_file):
                    bubble_sort_file(current_file)
                else:
                    print("Файл не выбран или не существует!")
            else:
                print("Неверный выбор!")
            
            wait()
        except KeyboardInterrupt:
            print("\nПрограмма прервана пользователем.")
            break
        except Exception as e:
            print(f"\nКритическая ошибка: {e}")
            print("Программа будет перезапущена через 3 секунды...")
            import time
            time.sleep(3)

if __name__ == "__main__":
    main()