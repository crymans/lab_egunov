N = 4
A = [
    [1, 2, 3, 4],
    [5, 6, 7, 8],
    [9, 10, 11, 12],
    [13, 14, 15, 16]
]

print("Исходная матрица:")
for row in A:
    print(row)
print()

# Треугольник 1: под главной диагональю (i > j) и над побочной (i + j < N-1)
# Треугольник 2: под главной диагональю (i > j) и под побочной (i + j > N-1)

triangle1 = []
triangle2 = []

# Собираем элементы первого треугольника (под главной и над побочной)
for i in range(N):
    for j in range(N):
        if i > j and i + j < N - 1:
            triangle1.append((i, j, A[i][j]))

# Собираем элементы второго треугольника (под главной и под побочной)
for i in range(N):
    for j in range(N):
        if i > j and i + j > N - 1:
            triangle2.append((i, j, A[i][j]))

print("Треугольник 1 (под главной и над побочной):")
print([(i, j, val) for i, j, val in triangle1])
print("Треугольник 2 (под главной и под побочной):")
print([(i, j, val) for i, j, val in triangle2])
print()

# Проверяем, что количество элементов в треугольниках совпадает
if len(triangle1) != len(triangle2):
    print("Ошибка: треугольники имеют разный размер!")
else:
    # Обмениваем элементы треугольников
    for idx in range(len(triangle1)):
        i1, j1, val1 = triangle1[idx]
        i2, j2, val2 = triangle2[idx]
        
        A[i1][j1] = val2
        A[i2][j2] = val1

print("Матрица после обмена:")
for row in A:
    print(row)