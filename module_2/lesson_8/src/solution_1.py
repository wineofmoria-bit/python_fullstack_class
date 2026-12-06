groceries: dict[str, int] = {'Яблоко': 100, 'Банан': 80, 'Кофе': 250, 'Чай': 150}
while True:
    try:
        print(f"Цена: {groceries[input('Введите товар: ')]} руб.")
    except KeyError:
        print(f'Товар закончился, обратитесь к администратору. В наличии: {set(groceries)}')