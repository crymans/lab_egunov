def input_string_list():
    n = int(input("Введите количество строк: "))
    strings = []
    for i in range(n):
        string = input(f"Введите строку {i+1}: ")
        strings.append(string)
    return strings

def count_consecutive_digits(s):
    max_count = 0
    current_count = 0
    
    for char in s:
        if char.isdigit():
            current_count += 1
            max_count = max(max_count, current_count)
        else:
            current_count = 0
    
    return max_count

def find_element_with_max_digits(lst):
    if not lst:
        return None, 0
    
    max_digits = 0
    result_element = lst[0]
    
    for element in lst:
        digit_count = count_consecutive_digits(element)
        if digit_count > max_digits:
            max_digits = digit_count
            result_element = element
    
    return result_element, max_digits

def main():
    strings = input_string_list()
    print("Исходный список строк:", strings)
    element, digit_count = find_element_with_max_digits(strings)
    if element is not None:
        print(f"Элемент с наибольшим числом подряд идущих цифр: '{element}'")
        print(f"Количество подряд идущих цифр: {digit_count}")
    else:
        print("Список пуст")

if __name__ == "__main__":
    main()
    
#переписать в один цикл 