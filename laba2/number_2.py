from typing import Optional
from math import log10, isclose

print('---------------Задание 2------------')
# отображение мат функций в питоночитаемом виде
def first(x):
    return -2 * x + 4

def second(x):
    return 2 * x + 4

def third(x):
    return -0.25 * x ** 2 + 1

e = 1e-10
# создание связки - мат функция = функция в представлении питона + ограничения
data_func = {
    '-2 * x + 4': (first, [0 - e, 6 + e]),
    '2 * x + 4': (second, [-6 - e, 0 + e]),
    '-0.25 * x ** 2 + 1': (third, [-6 - e, 6 + e]),
}

def main():
    x = float(input('[] Введите x: ')) 
    y = float(input('[] Введите y: '))
    data = [first(x), second(x), third(x)]
    # находится ли на границах функций
    if any(isclose(y, el) for el in data):
        return 'Принадлежит!'
    # проверка принадлежит ли точка одной из "полостей"
    if y > data[2] and y < data[1] and y < data[0]:
        return 'Принадлежит!'
    if y < data[2] and (y > data[1] or y > data[2]):
        return 'Принадлежит!' 
    return '[!] Не принадлежит!'

if __name__ == '__main__':
    print(main())