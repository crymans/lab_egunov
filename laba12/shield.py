text = [
    "Первое предложение со словом Москва.",
    "Второе предложение с длинным словом Электромагнитная.",
    "Третье предложение без особых слов.",
    "Четвертое предложение с еще одним словом Питон."
]

max_length = 0
target_sentence = None

for line in text:
    words = line.split()
    for word in words:
        cleaned_word = word.strip('.,!?;:()\"\'')
        if cleaned_word and cleaned_word[0].isupper():
            if len(cleaned_word) > max_length:
                max_length = len(cleaned_word)
                target_sentence = line

if target_sentence:
    text.remove(target_sentence)

for line in text:
    print(line)