def main():
    # Исходный текст (фрагмент из "Алисы в Стране Чудес")
    original_text = [
        "Алиса отдыхала на берегу         реки, ей было скучно,",
        "и она думала, что в этот знойный день нет ничего",
        "лучше, чем сидеть сложа руки. Вдруг мимо",
        "пробежал белый кролик с красными глазами.",
        "Он вынул из жилетного кармана часы и",
        "посмотрел на них. Алиса вскочила на ноги: 120 -     100 /     ",
        "20 она никогда не видела кролика с часами."
    ]

    # Рабочая копия текста
    text_lines = original_text.copy()
    
    operations_done = 0
    
    while True:
        # Показываем меню каждые 3 действия
        if operations_done % 3 == 0:
            print("\n" + "=" * 50)
            print("МЕНЮ ПРОГРАММЫ")
            print("=" * 50)
            print("1. Выровнять текст по левому краю")
            print("2. Выровнять текст по правому краю")
            print("3. Выровнять текст по ширине")
            print("4. Удаление всех вхождений заданного слова")
            print("5. Замена одного слова другим во всём тексте")
            print("6. Вычисление арифметических выражений")
            print("7. Найти и удалить предложение с самым длинным словом с заглавной буквы")
            print("0. Выход")
            print("=" * 50)
        
        # Вывод текущего текста
        print("\nТекущий текст:")
        for i, line in enumerate(text_lines, 1):
            print(f"{i}: {line}")
        
        choice = input("\nВыберите действие (1-7), 0 - выход: ").strip()
        
        if choice == '0':
            print("Выход из программы.")
            break
        elif choice == '1':
            text_lines = left_align(text_lines)
            operations_done += 1
        elif choice == '2':
            text_lines = right_align(text_lines)
            operations_done += 1
        elif choice == '3':
            text_lines = justify_text(text_lines)
            operations_done += 1
        elif choice == '4':
            word = input("Введите слово для удаления: ").strip()
            if word:
                text_lines = remove_word(text_lines, word)
                # Обновляем оригинальный текст после изменения
                original_text[:] = normalize_text(text_lines)
                operations_done += 1
        elif choice == '5':
            old_word = input("Введите слово для замены: ").strip()
            new_word = input("Введите новое слово: ").strip()
            if old_word and new_word:
                text_lines = replace_word(text_lines, old_word, new_word)
                # Обновляем оригинальный текст после изменения
                original_text[:] = normalize_text(text_lines)
                operations_done += 1
        elif choice == '6':
            text_lines = calculate_expressions(text_lines)
            # Обновляем оригинальный текст после изменения
            original_text[:] = normalize_text(text_lines)
            operations_done += 1
        elif choice == '7':
            text_lines = find_and_remove_sentence_with_longest_capital_word(text_lines)
            # Обновляем оригинальный текст после изменения
            original_text[:] = normalize_text(text_lines)
            operations_done += 1
        else:
            print("Неверный выбор. Попробуйте снова.")

def normalize_text(text):
    """Нормализация текста - удаление лишних пробелов"""
    normalized = []
    for line in text:
        words = line.split()
        normalized_line = ' '.join(words)
        normalized.append(normalized_line)
    return normalized

def left_align(text):
    """Выравнивание текста по левому краю"""
    # Просто нормализуем текст (убираем лишние пробелы)
    return normalize_text(text)

def right_align(text):
    """Выравнивание текста по правому краю"""
    # Сначала нормализуем текст
    normalized = normalize_text(text)
    
    if not normalized:
        return normalized
        
    max_len = max(len(line) for line in normalized)
    result = []
    for line in normalized:
        spaces = ' ' * (max_len - len(line))
        result.append(spaces + line)
    return result

def justify_text(text):
    """Выравнивание текста по ширине"""
    # Сначала нормализуем текст
    normalized = normalize_text(text)
    
    if not normalized:
        return normalized
        
    # Находим максимальную длину строки в нормализованном тексте
    max_len = max(len(line) for line in normalized)
    
    result = []
    for line in normalized:
        words = line.split()
        if len(words) <= 1:
            result.append(line)
            continue
        
        total_chars = sum(len(word) for word in words)
        total_spaces = max_len - total_chars
        spaces_between = total_spaces // (len(words) - 1)
        extra_spaces = total_spaces % (len(words) - 1)
        
        justified_line = words[0]
        for i in range(1, len(words)):
            spaces = spaces_between
            if i <= extra_spaces:
                spaces += 1
            justified_line += ' ' * spaces + words[i]
        
        result.append(justified_line)
    return result

def remove_word(text, word_to_remove):
    """Удаление всех вхождений заданного слова"""
    result = []
    for line in text:
        words = line.split()
        filtered_words = [word for word in words if word.lower() != word_to_remove.lower()]
        result.append(' '.join(filtered_words))
    return result

def replace_word(text, old_word, new_word):
    """Замена одного слова другим во всём тексте"""
    result = []
    for line in text:
        words = line.split()
        replaced_words = []
        for word in words:
            if word.lower() == old_word.lower():
                if word[0].isupper():
                    replaced_words.append(new_word[0].upper() + new_word[1:])
                else:
                    replaced_words.append(new_word)
            else:
                replaced_words.append(word)
        result.append(' '.join(replaced_words))
    return result

def calculate_expressions(text):
    """Вычисление арифметических выражений в тексте (вычитание и деление)"""
    def extract_expressions(full_text):
        """Извлечение математических выражений из текста"""
        expressions = []
        i = 0
        length = len(full_text)
        
        while i < length:
            if not full_text[i].isdigit():
                i += 1
                continue
                
            start = i
            has_operator = False
            expect_number = False
            
            while i < length:
                char = full_text[i]
                
                if char.isdigit():
                    if expect_number:
                        expect_number = False
                    i += 1
                elif char in '-/':
                    has_operator = True
                    expect_number = True
                    i += 1
                elif char.isspace():
                    i += 1
                else:
                    break
            
            if has_operator and not expect_number and i > start + 1:
                expr = full_text[start:i].strip()
                expressions.append((expr, start, i))
            
            if i == start:
                i += 1
        
        return expressions
    
    def evaluate_expression(expr):
        """Вычисление математического выражения"""
        clean_expr = expr.replace(" ", "")
        
        tokens = []
        current_number = ""
        
        for char in clean_expr:
            if char.isdigit():
                current_number += char
            else:
                if current_number:
                    tokens.append(int(current_number))
                    current_number = ""
                tokens.append(char)
        
        if current_number:
            tokens.append(int(current_number))
        
        # Проверяем корректность выражения
        if len(tokens) < 3 or not isinstance(tokens[0], int):
            return None
        
        # Сначала выполняем все операции деления
        i = 0
        while i < len(tokens):
            if tokens[i] == '/':
                if i + 1 >= len(tokens) or not isinstance(tokens[i + 1], int) or tokens[i + 1] == 0:
                    return None  # Деление на ноль
                
                result = tokens[i - 1] // tokens[i + 1]
                tokens = tokens[:i - 1] + [result] + tokens[i + 2:]
            else:
                i += 1
        
        # Затем выполняем все операции вычитания
        result = tokens[0]
        i = 1
        
        while i < len(tokens):
            if tokens[i] == '-':
                if i + 1 >= len(tokens) or not isinstance(tokens[i + 1], int):
                    return None
                
                result -= tokens[i + 1]
                i += 2
            else:
                i += 1
        
        return result
    
    # Объединяем текст для поиска выражений
    full_text = ' '.join(text)
    
    # Извлекаем математические выражения из текста
    expressions = extract_expressions(full_text)
    
    # Сортируем выражения по убыванию позиции начала
    expressions.sort(key=lambda x: x[1], reverse=True)
    
    # Заменяем каждое выражение на результат вычисления
    for expr, start, end in expressions:
        result = evaluate_expression(expr)
        if result is not None:
            full_text = full_text[:start] + str(result) + full_text[end:]
    
    # Разбиваем текст обратно на строки
    words = full_text.split()
    new_lines = []
    current_line = []
    current_length = 0
    
    for word in words:
        if current_length + len(word) + len(current_line) > 50:
            new_lines.append(' '.join(current_line))
            current_line = [word]
            current_length = len(word)
        else:
            current_line.append(word)
            current_length += len(word)
    
    if current_line:
        new_lines.append(' '.join(current_line))
    
    return new_lines

def find_and_remove_sentence_with_longest_capital_word(text_lines):
    """Найти и удалить предложение с самым длинным словом, начинающимся с заглавной буквы"""
    
    def split_into_sentences(text):
        """Разделение текста на предложения"""
        full_text = ' '.join(text)
        sentences = []
        current_sentence = []
        
        for char in full_text:
            current_sentence.append(char)
            if char in '.!?':
                sentence = ''.join(current_sentence).strip()
                if sentence:
                    sentences.append(sentence)
                current_sentence = []
        
        if current_sentence:
            sentences.append(''.join(current_sentence).strip())
        
        return sentences
    
    def find_longest_capital_word(sentence):
        """Найти самое длинное слово, начинающееся с заглавной буквы в предложении"""
        words = sentence.split()
        longest_word = ""
        max_length = 0
        
        for word in words:
            # Очищаем слово от знаков препинания
            clean_word = ''.join(c for c in word if c.isalpha())
            
            # Проверяем, что слово начинается с заглавной буквы и длиннее текущего максимального
            if clean_word and clean_word[0].isupper() and len(clean_word) > max_length:
                longest_word = clean_word
                max_length = len(clean_word)
        
        return longest_word, max_length
    
    # Получаем все предложения
    sentences = split_into_sentences(text_lines)
    
    if not sentences:
        print("В тексте не найдено предложений.")
        return text_lines
    
    # Ищем предложение с самым длинным словом, начинающимся с заглавной буквы
    max_length = 0
    target_sentence = None
    longest_word = ""
    
    for sentence in sentences:
        word, length = find_longest_capital_word(sentence)
        if length > max_length:
            max_length = length
            target_sentence = sentence
            longest_word = word
    
    if target_sentence and longest_word:
        print(f"Найдено предложение с самым длинным словом с заглавной буквы:")
        print(f"Слово: '{longest_word}' (длина: {max_length})")
        print(f"Предложение: «{target_sentence}»")
        
        # Удаляем предложение из текста
        full_text = ' '.join(text_lines)
        new_full_text = full_text.replace(target_sentence, '').replace('  ', ' ').strip()
        
        # Разбиваем обратно на строки
        words = new_full_text.split()
        new_text = []
        current_line = []
        line_length = 0
        
        for word in words:
            if line_length + len(word) + len(current_line) > 50:
                new_text.append(' '.join(current_line))
                current_line = [word]
                line_length = len(word)
            else:
                current_line.append(word)
                line_length += len(word)
        
        if current_line:
            new_text.append(' '.join(current_line))
        
        print("Предложение удалено из текста.")
        return new_text
    else:
        print("Не удалось найти подходящее предложение.")
        return text_lines

if __name__ == "__main__":
    main()