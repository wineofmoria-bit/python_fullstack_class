synonyms: dict[str, str] = {'Красивый': 'Прекрасный', 'Уродливый': 'Некрасивый', 'Сложный': 'Запутанный', 'Простой': 'Легкий'}
synonyms_reversed: dict[str, str] = {value:key for key, value in synonyms.items()}
synonyms.update(synonyms_reversed)
while True:
    word: str = input('Введите слово: ')
    if word != '':
        try:
            print(f"Синоним: {synonyms[word]}")
        except KeyError:
            if input("Такого слова ещё нет в словаре. Хотите добавить? (y/n): ") == 'y':
                synonym: str = input(f"Введите синоним для «{word}»: ")
                synonyms[word] = synonym
                synonyms[synonym] = word
                print(f"Пара «{word}:{synonym}» добавлена!")