def calculate_discount(prices_f: tuple[int, ...]) -> float:
    discount: float = sum(prices_f[:-1]) * prices_f[-1] / 100
    return discount

while True:
    prices: tuple[int, ...] = tuple(int(i) for i in input("Введите цены и скидку: ").split(",") if i.strip().isdigit())

    if len(prices) >= 2:
        print(f'Сумма скидки: {calculate_discount(prices):.0f}')
    else:
        print('Пример ввода: 100, 200, 300, 10')