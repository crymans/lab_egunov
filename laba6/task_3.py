def find_kth_extremum(numbers, k):
    extrema = []
    for i in range(1, len(numbers) - 1):
        if (numbers[i] > numbers[i - 1] and numbers[i] > numbers[i + 1]) or \
           (numbers[i] < numbers[i - 1] and numbers[i] < numbers[i + 1]):
            extrema.append(numbers[i])

    if 0 < k <= len(extrema):
        return extrema[k - 1]
    else:
        return None

def main():
    numbers = list(map(int, input("Введите элементы списка через пробел: ").split()))
    k = int(input("Введите номер экстремума K: "))
    result = find_kth_extremum(numbers, k)
    if result is not None:
        print(f"{k}-й экстремум в списке: {result}")
    else:
        print(f"{k}-й экстремум не найден")

if __name__ == "__main__":
    main()