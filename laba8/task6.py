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

def transpose_matrix(matrix):
    n = len(matrix)
    for i in range(n):
        for j in range(i + 1, n):
            matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]

if __name__ == "__main__":
    matrix = input_square_matrix()
    print_matrix(matrix, "Исходная матрица:")
    transpose_matrix(matrix)
    print("\nПосле транспонирования:")
    print_matrix(matrix, "Транспонированная матрица:")