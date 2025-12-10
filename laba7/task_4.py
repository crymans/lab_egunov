def input_string_list():
    n = int(input("Введите количество строк: "))
    strings = []
    for i in range(n):
        string = input(f"Введите строку {i+1}: ")
        strings.append(string)
    return strings

def is_uppercase_consonant(char: str):
    return (char.isupper() and char.isalpha() and 
            char not in 'AEIOU' and 'A' <= char <= 'Z')

def replace_uppercase_consonants_in_string(s):
    """Замена заглавных согласных на строчные в одной строке"""
    result = ''
    for char in s:
        if is_uppercase_consonant(char):
            result += char.lower()
        else:
            result += char
    return result

def replace_uppercase_consonants(lst):
    for i, s in enumerate(lst):
        lst[i] = replace_uppercase_consonants_in_string(s)
    return lst

def main():
    strings = input_string_list()
    print("Исходный список строк:", strings)
    modified_strings = replace_uppercase_consonants(strings)
    print("Измененный список строк:")
    for i, string in enumerate(modified_strings, 1):
        print(f"{i}: '{string}'")

if __name__ == "__main__":
    main()