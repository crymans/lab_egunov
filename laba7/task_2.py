def input_list():
    try:
        numbers = list(map(int, input("Введите целые числа через пробел: ").split()))
        return numbers
    except ValueError:
        print("Ошибка: введите только целые числа!")
        return input_list()

def add_doubled_after_multiples_of_three(lst):
    cnt3 = 0
    for el in lst:
        if el % 3 == 0 and el != 0:
            cnt3 += 1
        cnt3 += 1
    result = [0] * cnt3
    i = 0
    j = 0
    while i < len(lst):
        result[j] = lst[i]
        j += 1
        if lst[i] % 3 == 0 and lst[i] != 0:  # 0 тоже кратен 3
            result[j] = lst[i] * 2
            j += 1
        i += 1
    return result

def main():
    # Ввод
    numbers = input_list()
    print("Исходный список:", numbers)
    
    # Обработка
    modified_numbers = add_doubled_after_multiples_of_three(numbers)
    
    # Вывод
    print("Измененный список:", modified_numbers)

if __name__ == "__main__":
    main()

# remove append!