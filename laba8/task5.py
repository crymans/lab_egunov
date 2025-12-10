def input_square_matrix():
    while True:
        try:
            n = int(input("Введите размер квадратной матрицы: "))
            if n <= 0:
                print("Размер должен быть положительным числом")
                continue
                
            print("Введите матрицу построчно:")
            matrix = []
            for i in range(n):
                while True:
                    row = list(map(int, input(f"Строка {i+1}: ").split()))
                    if len(row) != n:
                        print(f"Ошибка: должно быть {n} элементов")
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

def find_max_above_main_diagonal(matrix):
    """Поиск максимального значения над главной диагональю"""
    n = len(matrix)
    max_val = float('-inf')
    
    for i in range(n):
        for j in range(i + 1, n):
            if matrix[i][j] > max_val:
                max_val = matrix[i][j]
    
    return max_val

def find_min_below_secondary_diagonal(matrix):
    """Поиск минимального значения под побочной диагональю"""
    n = len(matrix)
    min_val = float('inf')
    
    for i in range(n):
        for j in range(n - i, n):
            if matrix[i][j] < min_val:
                min_val = matrix[i][j]
    
    return min_val

# Основная программа
if __name__ == "__main__":
    matrix = input_square_matrix()
    print_matrix(matrix, "Исходная матрица:")
    
    max_above = find_max_above_main_diagonal(matrix)
    min_below = find_min_below_secondary_diagonal(matrix)
    
    print(f"\nМаксимальное значение над главной диагональю: {max_above}")
    print(f"Минимальное значение под побочной диагональю: {min_below}")