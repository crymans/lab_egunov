def input_list():
    try:
        numbers = list(map(int, input("Введите целые числа через пробел: ").split()))
        return numbers
    except ValueError:
        print("Ошибка: введите только целые числа!")
        return input_list()

def remove_negative_elements(lst):
    write_index = 0
    for read_index in range(len(lst)):
        if lst[read_index] >= 0: 
            lst[write_index] = lst[read_index]
            write_index += 1
    return (lst, write_index)

def main():
    numbers = input_list()
    print("Исходный список:", numbers)
    modified_numbers, idx = remove_negative_elements(numbers)
    print("Измененный список:", end=' ')
    for i in range(idx):
        print(modified_numbers[i], end=' ')
    
if __name__ == "__main__":
    main()
    print('')

#сдвигами!