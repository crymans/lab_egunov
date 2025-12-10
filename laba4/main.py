from math import factorial, isclose
import logging

def func(x, a):
    return 


def main():
    try:
        result =  '''-------------------------------\n'''
        result += '''| № итерации |   t   |   s   |\n'''
        iteration = int(input("Введите кол-во итераций: "))
        eps = float(input('Введите eps-точность: '))
        step_print = float(input('Введите шаг печати: '))
        answer = 1
        for n in range(1, iteration + 1):
            element = (-1) ** (n) * (1 / factorial(n))
            answer += element
            if n % step_print == 0:
                result += f'| № {n}        | {element} | {answer} |\n'
            if not(abs(element) > abs(eps)):
                break
        result += '-------------------------------\n\n'

        if abs(element) > abs(eps):
            result += f'\nТочности достичь неудалось!\n'
        else:
            result += f'Сумма бесконечного ряда : {answer}, '
            result += f'вычислена за {n} итераций'
        return result
    
    except:
        return 'Неверный ввод!'

if __name__ == '__main__':
    print(main())


