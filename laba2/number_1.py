from typing import Optional
from math import log10, isclose


print('---------------Задание 1------------')

# создание всех математических функций для удобства работы
def first(x):
    try:
        return -log10(x + 5)
    except:
        return '[!] Значение функции не определено'

def second(x):
    try:
        return (4 - (x + 2) ** 2) ** 0.5
    except:
        return '[!] Значение функции не определено'

def third(x):
    try:
        return x ** 0.5
    except:
        return '[!] Значение функции не определено'

def fourth(x):
    try:
        return -x + 6
    except:
        return '[!] Значение функции не определено'

e = 1e-10

# связка - мат функция = функция в представлении питона + ограничения
data_func = {
    '-log(x+5)': (first, [float('-inf'), -4 + e]),
    'x ** 0.5': (third, [float('-inf'), 4 + e]),
    '-x + 6': (fourth, [4 + e, float('inf')]),
    '(4 - (x + 2) ** 2) ** 0.5': (second, [float('-inf'), float('inf')]),
}

# проверка одз
def check_odz(x: int, data: list):
    start, stop = data
    if start < x and x < stop:
        return True
    return False

# вычисление результата
def calc_result(func: str, x: float):
    data = data_func[func]
    if not check_odz(x, data[1]):
        return '[!] Значение функции не определено'
    return data[0](x)


def main():
    x = float(input(f'Введите аргумент: '))
    # вычисление значения для каждой функции
    for key in data_func.keys():
        res = calc_result(key, x)
        if type(res) not in [str, complex]:
            return res
    return "[!] Значение функции не определено"

if __name__ == '__main__':
    print(main())