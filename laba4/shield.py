from math import factorial


def func(x, n):
    ans = (-1) ** (n - 1) * ((2*n - 1) / \
                             (factorial(2*n))) * x ** (2*n) 
    print(ans)
    return ans

def main():
    try:
        x = int(input("Введите x: "))
        eps = float(input('Введите eps-точность: '))
        answer = 0
        element = float('inf')
        n = 0
        while abs(element) > abs(eps):
            element = func(x, n)
            answer += element
            n += 1

        return f'Сумма ряда {answer}'
    
    except:
        return 'Неверный ввод!'

if __name__ == '__main__':
    print(main())




