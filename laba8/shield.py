
def main():
    n = int(input('n:'))
    m = int(input('m: '))
    R = [list(map(int, input(f'Строка {i + 1}. ').split())) for i in range(n)]

    A = []
    for j in range(m):
        for i in range(n):
            if R[i][j] != 0:
                A.append(R[i][j])

    positive_count = 0
    third_positive_idx = -1

    for idx, val in enumerate(A):
        if val > 0:
            positive_count += 1
            if positive_count == 3:
                third_positive_idx = idx
                break

    if positive_count < 3:
        print("В векторе A меньше трех положительных элементов")
    else:
        product = 1
        for idx, val in enumerate(A):
            if idx != third_positive_idx:
                product *= val
        A[third_positive_idx] = product
        for row in R:
            print(' '.join(map(str, row)))
        print(A)

if __name__ == '__main__':
    main()