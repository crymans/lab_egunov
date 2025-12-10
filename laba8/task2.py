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

def count_negative_elements(row):
    count = 0
    for x in row:
        if x < 0:
            count += 1
    return count

def find_min_max_negative_indices(matrix):
    min_idx = 0
    max_idx = 0
    min_value = float('inf')
    max_value = float('-inf')
    k = 0
    while k < len(matrix):
        current_negative_counts = count_negative_elements(matrix[k])
        if current_negative_counts < min_value:
            min_value = current_negative_counts
            min_idx = k
        if current_negative_counts > max_value:
            max_value = current_negative_counts
            max_idx = k
        k += 1
    
    return min_idx, max_idx, min_value, max_value

def swap_min_max_negative_rows(matrix):
    min_idx, max_idx, min_count, max_count = find_min_max_negative_indices(matrix)
    matrix[max_idx], matrix[min_idx] = matrix[min_idx], matrix[max_idx]
    
    return min_idx, max_idx, min_count, max_count

if __name__ == "__main__":
    matrix = input_matrix()
    print_matrix(matrix, "Исходная матрица:")
    
    min_idx, max_idx, min_count, max_count = swap_min_max_negative_rows(matrix)
    
    print(f"\nПерестановка строк:")
    print(f"Строка {min_idx + 1} (min отрицательных: {min_count}) и строка {max_idx + 1} (max отрицательных: {max_count})")
    print_matrix(matrix, "Измененная матрица:")

#memory