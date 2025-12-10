# ===== ВСПОМОГАТЕЛЬНЫЕ ФУНКЦИИ ДЛЯ ПРОВЕРКИ ВВОДА =====

def is_integer(s):
    """Проверяет, является ли строка целым числом"""
    if not s:
        return False
    if s[0] == '-':
        s = s[1:]
    elif s[0] == '+':
        s = s[1:]
    
    if not s:
        return False
    
    for char in s:
        if char < '0' or char > '9':
            return False
    return True

def input_int(prompt):
    """Ввод целого числа с проверкой"""
    while True:
        s = input(prompt).strip()
        if is_integer(s):
            return int(s)
        print("Ошибка: введите целое число")

def input_positive_int(prompt):
    """Ввод положительного целого числа"""
    while True:
        n = input_int(prompt)
        if n > 0:
            return n
        print("Ошибка: число должно быть положительным")

def input_array(n, prompt):
    """Ввод массива из n элементов"""
    arr = []
    print(prompt)
    for i in range(n):
        while True:
            s = input(f"Элемент {i+1}: ").strip()
            if is_integer(s):
                arr.append(int(s))
                break
            print("Ошибка: введите целое число")
    return arr

def input_matrix(rows, cols, prompt):
    """Ввод матрицы rows x cols"""
    print(prompt)
    matrix = []
    for i in range(rows):
        row = []
        for j in range(cols):
            while True:
                s = input(f"Элемент [{i+1},{j+1}]: ").strip()
                if is_integer(s):
                    row.append(int(s))
                    break
                print("Ошибка: введите целое число")
        matrix.append(row)
    return matrix

def input_char_matrix(rows, cols, prompt):
    """Ввод матрицы символов"""
    print(prompt)
    matrix = []
    for i in range(rows):
        row = []
        for j in range(cols):
            while True:
                s = input(f"Символ [{i+1},{j+1}]: ").strip()
                if len(s) == 1:
                    row.append(s)
                    break
                print("Ошибка: введите один символ")
        matrix.append(row)
    return matrix

def print_matrix(matrix, title="Матрица"):
    """Красивый вывод матрицы"""
    print(f"\n{title}:")
    for row in matrix:
        print("|", end="")
        for elem in row:
            print(f"{elem:6}", end="")
        print(" |")