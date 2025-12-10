from math import sin

def trapezoidal_rule(f, a, b, n):
    h = (b - a) / n
    total = 0.5 * (f(a) + f(b)) 
    # Суммируем значения функции в промежуточных точках
    for i in range(1, n):
        total += abs(f(a + i * h))
    return abs(total * h)

if __name__ == "__main__":
    def f(x):
        return sin(x)
    a = float(input('Старт: '))
    b = float(input('Конец: '))
    n = int(input('Шаг: '))
    result = trapezoidal_rule(f, a, b, n)
    print(f"Приближенная площадь под графиком: {result:.6f}")