def format_str(data):
    return (str(data).replace("'", '').replace('{', '').replace('}', '').replace(' ', ''))

def parse_data(data: list[str]):
    answer = {'id': 0, 'name': '', 'age': 0, 'is_student': False}
    for el in data:
        if 'id' in el:
            answer['id'] = int(el.replace('id:', ''))
        elif 'name' in el:
            answer['name'] = el.replace('name:', '')
        elif 'age' in el:
            answer['age'] = int(el.replace('age:', ''))
        elif 'is_student' in el:
            answer['is_student'] = bool(el.replace('is_student:', ''))
    return answer

def write_data(path: str, data: list[dict]) -> bool:
    with open(path, 'w') as file:
        for el in data:
            file.write(f'{format_str(el)}\n')
    return True

def read_file(path: str) -> list[dict]:
    with open(path) as file:
        data = file.read().split('\n')
        answer = []
        for i in range(len(data)):
            if len(data[i]) > 3:
                answer.append(parse_data(data[i].split(',')))
    return answer

def create_base_data(path: str) -> bool:
    data = []
    for i in range(10):
        data.append({
            'id': i,
            'name': f'sasha_{i}',
            'age': i,
            'is_student': True
        })
    return write_data(path, data)

def output_data(path: str) -> list[dict]:
    data = read_file(path)
    for i, row in enumerate(data):
        print(f'{i + 1}. {format_str(row)}')

def add_data(path: str, data: str):
    data = format_str(parse_data(data.split(',')))
    before = read_file(path)
    to_add = [format_str(el) for el in before] + [data]
    return write_data(path, to_add)

def search(path: str, query: list[str]):
    data = read_file(path)
    answer = []

    for el in data:
        cnt = 0
        for param in query:
            if param in format_str(el):
                cnt += 1
        if cnt == len(query):
            answer.append(el)
    print(answer)

def sort_db(path: str, query: list):
    data = read_file(path)
    
    def support_for_sort(a):
        return tuple(a[param] for param in query)
    data.sort(key=support_for_sort)
    return write_data(path, data)



def main():
    try:
        operations_done = 0
        current_file = 'db.txt'
        while True:
            # Показываем меню каждые 3 действия
            if operations_done % 3 == 0:
                print("\n" + "=" * 50)
                print("МЕНЮ ПРОГРАММЫ")
                print("=" * 50)
                print("1. Выбрать файл для работы.")
                print("2. Инициализировать базу данных")
                print("3. Вывести содержимое базы данных.")
                print("4. Добавить запись в конец базы данных.")
                print("5. Поиск по одному полю.")
                print("6. Поиск по двум полям.")
                print("7. Упорядочить записи в БД по выбранному пользователем полю.")
                print("8. Упорядочить записи в БД по двум выбранным пользователем полям.")
                print("0. Выход")
                print("=" * 50)
            
            choice = input("\nВыберите действие (1-8), 0 - выход: ").strip()
            
            if choice == '0':
                print("Выход из программы.")
                break
            elif choice == '1':
                current_file = input("Введите путь до файла: ").strip()
                operations_done += 1
            elif choice == '2':
                create_base_data(current_file)
                operations_done += 1
            elif choice == '3':
                output_data(current_file)
                operations_done += 1
            elif choice == '4':
                data = input("Введите запись, разделитель ,: ").strip()
                if data:
                    add_data(current_file, data)
                    operations_done += 1
            elif choice in ['5', '6']:
                search_data = input("Поля для поиска, формат id:5,name:gaz: ").strip()
                if search_data:
                    search(current_file, search_data.split(','))
                    operations_done += 1
            elif choice in ['7', '8']:
                sort_data = input("Поля для сортировки, формат id,name: ").strip()
                if sort_data:
                    sort_db(current_file, sort_data.split(','))
                    operations_done += 1
            else:
                print("Неверный выбор. Попробуйте снова.")
    except Exception as e:
        print(f'Ошибка во время выполнения программы: \n {e}')

if __name__ == '__main__':
    main()