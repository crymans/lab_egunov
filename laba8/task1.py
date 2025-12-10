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

def find_max_sequence_row(matrix):
    """Поиск строки с максимальной последовательностью одинаковых элементов"""
    max_row_index = 0
    max_sequence_length = 1
    
    for i, row in enumerate(matrix):
        current_seq = 1
        max_in_row = 1
        
        for j in range(1, len(row)):
            if row[j] == row[j-1]:
                current_seq += 1
                max_in_row = max(max_in_row, current_seq)
            else:
                current_seq = 1
        
        if max_in_row > max_sequence_length:
            max_sequence_length = max_in_row
            max_row_index = i
    
    return max_row_index, max_sequence_length

# Основная программа
if __name__ == "__main__":
    matrix = input_matrix()
    print_matrix(matrix, "Исходная матрица:")
    
    row_idx, seq_len = find_max_sequence_row(matrix)
    print(f"\nСтрока с наибольшим количеством подряд идущих одинаковых элементов: {row_idx + 1}")
    print(f"Максимальная длина последовательности: {seq_len}")
    print("Строка:", ' '.join(map(str, matrix[row_idx])))