def main():
    
    numbers = list(map(int, input("Введите элементы списка через пробел: ").split()))
    element = int(input("Введите элемент для добавления: "))
    index = int(input("Введите индекс для добавления: "))
    numbers.insert(index, element)
    print("Измененный список:", numbers)

if __name__ == "__main__":
    main()