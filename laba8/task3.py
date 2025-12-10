def input_matrix():
    """Ввод и валидация матрицы"""
    while True:
        try:
            rows, cols = map(int, input("Введите количество строк и столбцов через пробел: ").split())
            if rows <= 0 or cols <= 0:
                print("Размеры должны быть положительными числами")
                continue
                
            print("Введите матрицу построчно:")
            matrix = []
            for i in range(rows):
                while True:
                    row = list(map(int, input(f"Строка {i+1}: ").split()))
                    if len(row) != cols:
                        print(f"Ошибка: должно быть {cols} элементов")
                        continue
                    matrix.append(row)
                    break
            return matrix
        except ValueError:
            print("Ошибка ввода. Проверьте корректность данных")

def print_matrix(matrix, title="Матрица:"):
    print(f"\n{title}")
    for row in matrix:
        print(' '.join(f"{x:6d}" for x in row))

def is_prime(n):
    if n <= 1:
        return False
    if n <= 3:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
    return True

def find_column_with_max_primes(matrix):
    """Поиск столбца с максимальным количеством простых чисел"""
    cols = len(matrix[0])
    mx_prime = {'cnt':0, 'col':0}
    
    # Подсчет простых чисел в каждом столбце
    for j in range(cols):
        count = 0
        for i in range(len(matrix)):
            if is_prime(matrix[i][j]):
                count += 1
        if count > mx_prime['cnt']:
            mx_prime['cnt'] = count
            mx_prime['col'] = j
    
    return mx_prime['col'], mx_prime['cnt']

if __name__ == "__main__":
    matrix = input_matrix()
    print_matrix(matrix, "Исходная матрица:")
    col_idx, prime_count = find_column_with_max_primes(matrix)
    print(f"\nСтолбец с наибольшим количеством простых чисел: {col_idx + 1}")
    print(f"Количество простых чисел: {prime_count}")
    print("Столбец:", [matrix[i][col_idx] for i in range(len(matrix))])

#append remove