
def sort_(data):
    mn, mx = float('inf'), float('-inf')
    for el in data:
        if el < mn:
            mn = el
        if el > mx:
            mx = el
    return (mn, mx)

def swap_min_max(numbers):
    """Обмен местами минимального и максимального элементов"""
    if len(numbers) < 2:
        return numbers
    
    # Находим индексы минимального и максимального элементов
    min_index = numbers.index(sort_(numbers)[0])
    max_index = numbers.index(sort_(numbers)[1])
    
    # Меняем местами
    numbers[min_index], numbers[max_index] = numbers[max_index], numbers[min_index]
    
    return numbers

def main():
    # Ввод списка
    numbers = list(map(int, input("Введите элементы списка через пробел: ").split()))
    
    # Обмен минимального и максимального элементов
    result = swap_min_max(numbers.copy())
    
    # Вывод результата
    print("Исходный список:", numbers)
    print("Список после обмена min и max:", result)

if __name__ == "__main__":
    main()