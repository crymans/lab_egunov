import re

def input_string_list():
    n = int(input("Введите количество строк: "))
    strings = []
    for i in range(n):
        string = input(f"Введите строку {i+1}: ")
        strings.append(string)
    return strings

def check_alpha(text):
    return bool(re.match(r'^[euioa]+$', text, flags=re.IGNORECASE))


def transpond(data: list):
    write_idx = 0
    for read_idx in range(len(data)):
        if not check_alpha(data[read_idx]):
            data[write_idx] = data[read_idx]
            write_idx += 1
    return data[:write_idx]

def main():
    strings = input_string_list()
    print(transpond(strings))

if __name__ == "__main__":
    main()