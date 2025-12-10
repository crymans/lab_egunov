def insert_element_algorithmic(lst, element, index):
    new_list = [0] * (len(lst) + 1)
    for i in range(index):
        new_list[i] = lst[i]
    new_list[index] = element
    for i in range(index, len(lst)):
        new_list[i + 1] = lst[i]
    return new_list

def main():
    numbers = list(map(int, input("Введите элементы списка через пробел: ").split()))
    element = int(input("Введите элемент для добавления: "))
    index = int(input("Введите индекс для добавления: "))
    numbers = insert_element_algorithmic(numbers, element, index)
    print("Измененный список:", numbers)

if __name__ == "__main__":
    main()