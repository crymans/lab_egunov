# ввод данных
def calc(a, b, c):
    answer = []
    # обработка в зависимости от а
    if a != 0:
        d = b * b - 4 * a * c
        # случаи более 1 корня
        if d > 0:
            answer.append((-b + d ** 0.5) / (2 * a))
            answer.append((-b - d ** 0.5) / (2 * a))
        elif d == 0:
            answer.append(-b / (2 * a))
        else:
            print('Ошибка')
    else: 
        if b == 0 and c == 0:
            answer.append('Любой')
        if b != 0 and c != 0:
            answer.append(-c / b)
    if answer == []:
        return "Пусто!"
    return answer

def main():
    a, b, c = [float(input(f'Введите значение {el}: ')) for el in ['a', 'b', 'c']]
    return calc(a, b, c)

if __name__ == '__main__':
    print(main())

