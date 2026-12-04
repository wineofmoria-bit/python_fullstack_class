while True:
    goods: list[str] = input('Введите товары через запятую:').split(', ')
    print(f"Товары с нечетными индексами: {', '.join(goods[1::2])}")