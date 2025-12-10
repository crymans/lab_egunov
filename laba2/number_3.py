from typing import Optional
from math import log10, isclose

print('---------------Задание 3------------')
# отображение мат функций в питоночитаемом виде
def f1(x):
    try:
        return -0.125 * (x + 9) ** 2 + 8
    except:
        return False

def f2(x):
    try:
        return -0.125 * (x - 9) ** 2 + 8
    except:
        return False
    
def f3(x):
    try:
        return 7 * (x + 8) ** 2 + 1
    except:
        return False

def f3_reverse(y):
    try:
        x = ((y - 1) / 7) ** 0.5 - 8
        if type(x) is complex:
            return False
        return x
    except:
        return False

def f4(x):
    try:
        return 7 * (x - 8) ** 2 + 1
    except:
        return False
    
def f5(x):
    try:
        return (1 / 49) * (x + 1) ** 2
    except:
        return False
    
def f6(x):
    try:
        return (1 / 49) * (x - 1) ** 2
    except:
        return False
    
def f7(x):
    try:
        return -4 * x ** 2 + 2
    except:
        return False
    
def f8(x):
    try:
        return 4 * x ** 2 - 6
    except:
        return False

def f9(x):
    try:
        return (-1 / 16) * x ** 2
    except:
        return False
    
def f10(x):
    try:
        return (-1 / 16) * x ** 2
    except:
        return False
    
def f11(x):
    try:
        return (1 / 3) * (x + 5) ** 2 - 7
    except:
        return False
    
def f12(x):
    try:
        return (1 / 3) * (x - 5) ** 2 - 7
    except:
        return False
    
def f13(x):
    try:
        return -2 * (x + 1) ** 2 - 2
    except:
        return False

def f13_reverse(y):
    try:
        x = ((y + 2) / -2) ** 0.5 - 1
        if type(x) is complex:
            return False
        return x
    except:
        return False
    
def f14(x):
    try:
        return -2 * (x - 1) ** 2 - 2
    except:
        return False
    
def f15(x):
    try:
        return 1.5 * x + 2
    except:
        return False

def f16(x):
    try:
        return -1.5 * x + 2
    except:
        return False

def f17(x):
    try:
        return 1
    except:
        return False

def f18(x):
    try:
        return -1
    except:
        return False

e = 1e-10
# создание связки - мат функция = функция в представлении питона + ограничения
data_func = {
    '-0.125 * (x + 9) ** 2 + 8': (f1, [-9 - e, -1]),
    # '-0.125 * (x - 9) ** 2 + 8': (f2, [1 - e, 9 + e]),
    '7 * (x + 8) ** 2 + 1': (f3, [-9 - e, -8 + e]),
    # '7 * (x - 8) ** 2 + 1': (f4, [8 - e, 9 + e]),
    '(1 / 49) * (x + 1) ** 2': (f5, [-8 - e, -1 + e]),
    # '(1 / 49) * (x - 1) ** 2': (f6, [1 - e, 8 + e]),
    '-4 * x ** 2 + 2': (f7, [-1 - e, 1 + e]),
    '4 * x ** 2 - 6': (f8, [-1 - e, 1 + e]),
    '(-1 / 16) * x ** 2': (f9, [-8 - e, -1 + e]),
    # '(-1 / 16) * x ** 2': (f10, [1 - e, 8 + e]),
    '(1 / 3) * (x + 5) ** 2 - 7': (f11, [-8 - e, -2 + e]),
    # '(1 / 3) * (x - 5) ** 2 - 7': (f12, [2 - e, 8 + e]),
    '-2 * (x + 1) ** 2 - 2': (f13, [-2 - e, -1 + e]),
    # '-2 * (x - 1) ** 2 - 2': (f14, [1 - e, 2 - e]),
    # '1.5 * x + 2': (f15, [0 - e, 2 + e]),
    '-1.5 * x + 2': (f16, [-2 - e, 0 + e]),
    '1': (f17, [-2 - e, 0 + e]),
    '-1': (f18, [-2 - e, 0 + e]),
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
        return 10e10
    return data[0](x)

def main():
    x = float(input('[] Введите x: ')) 
    y = float(input('[] Введите y: '))
    # отражение точки относительно оси y
    x = -abs(x)
    data = [calc_result(key, x) for key in data_func.keys()]
    # находится ли на границах функций
    if any(isclose(y, el) for el in data):
        return 'Принадлежит!'
    res2_x = f3_reverse(y)
    # проверка принадлежит ли точка одной из "полостей"
    if y < data[0] and res2_x > x and y > data[2]:
        return 'Принадлежит!'
    if y < data[5] and y > data[6] and x <= -1:
        res13_x = f13_reverse(y)
        if (data[7] != False and x < res13_x) or data[7] == False:
            return 'Принадлежит!' 
    if y < data[3] and y > data[4] and x >= -1:
        return 'Принадлежит!' 
    return '[!] Не принадлежит!'

if __name__ == '__main__':
    print(main())