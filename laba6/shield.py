
def test(data):
    after = []
    for (idx, elemnt) in enumerate(data):
        after.append(elemnt)
        after.append(sum(data[0:idx + 1]))
    return after


def main():
    numbers = list(map(int, input("Введите элементы списка через пробел: ").split()))
    numbers = test(numbers)
    print("Измененный список:", numbers)

if __name__ == '__main__':
    main()