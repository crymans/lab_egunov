def delete_element_algorithmic(lst, index):
    new_list = [0] * (len(lst) - 1)
    for i in range(index):
        new_list[i] = lst[i]
    for i in range(index + 1, len(lst)):
        new_list[i - 1] = lst[i]
    return new_list

def main():
    numbers = list(map(int, input("Введите элементы списка через пробел: ").split()))
    index = int(input("Введите индекс элемента для удаления: "))
    numbers = delete_element_algorithmic(numbers, index)
    print("Измененный список:", numbers)

if __name__ == "__main__":
    main()