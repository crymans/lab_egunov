def find_sequence(numbers):
    if not numbers:
        return []
    
    max_sequence = []
    current_sequence = []
    
    for i in range(len(numbers)):
        # Проверяем, четное ли число и больше ли предыдущего
        if numbers[i] % 2 == 0:
            if not current_sequence or numbers[i] > current_sequence[-1]:
                current_sequence.append(numbers[i])
            else:
                # Начинаем новую последовательность
                if len(current_sequence) > len(max_sequence):
                    max_sequence = current_sequence.copy()
                current_sequence = [numbers[i]]
        else:
            # Завершаем текущую последовательность
            if len(current_sequence) > len(max_sequence):
                max_sequence = current_sequence.copy()
            current_sequence = []
    # Проверяем последнюю последовательность
    if len(current_sequence) > len(max_sequence):
        max_sequence = current_sequence
    
    return max_sequence

def main():
    numbers = list(map(int, input("Введите элементы списка через пробел: ").split()))
    result = find_sequence(numbers)
    if result:
        print("Наиболее длинная возрастающая последовательность четных чисел:", result)
        print("Длина последовательности:", len(result))
    else:
        print("В списке нет возрастающих последовательностей четных чисел")

if __name__ == "__main__":
    main()