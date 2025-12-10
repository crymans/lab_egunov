def main():
    numbers = list(map(int, input("Введите элементы списка через пробел: ").split()))
    index = int(input("Введите индекс элемента для удаления: "))
    del numbers[index]
    print("Измененный список:", numbers)

if __name__ == "__main__":
    main()