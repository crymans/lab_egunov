def input_matrix():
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

def find_min_max_sum_indices(matrix):
    cols = len(matrix[0])
    # col_sums = []
    
    # for j in range(cols):
    #     total = 0
    #     for i in range(len(matrix)):
    #         total += matrix[i][j]
    #     col_sums.append(total)
    
    min_idx = 0
    max_idx = 0
    min_value = float('inf')
    max_value = float('-inf')
    
    for i in range(1, cols):
        sm = 0
        for el in matrix[i]:
            sm += el
        if sm < min_value:
            min_value = sm
            min_idx = i
        if sm > max_value:
            max_value = sm
            max_idx = i 
    
    return min_idx, max_idx, min_value, max_value

def swap_min_max_sum_columns(matrix):
    """Перестановка столбцов с минимальной и максимальной суммой"""
    min_idx, max_idx, min_sum, max_sum = find_min_max_sum_indices(matrix)
    
    # Перестановка столбцов
    for i in range(len(matrix)):
        matrix[i][max_idx], matrix[i][min_idx] = matrix[i][min_idx], matrix[i][max_idx]
    
    return min_idx, max_idx, min_sum, max_sum

if __name__ == "__main__":
    matrix = input_matrix()
    print_matrix(matrix, "Исходная матрица:")
    
    min_idx, max_idx, min_sum, max_sum = swap_min_max_sum_columns(matrix)
    
    print(f"\nПерестановка столбцов:")
    print(f"Столбец {min_idx + 1} (min сумма: {min_sum}) и столбец {max_idx + 1} (max сумма: {max_sum})")
    print_matrix(matrix, "Измененная матрица:")