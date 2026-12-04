prices: list[int] = [int(i) for i in input("Введите цены: ").split(", ")]
average: float = sum(prices) / len(prices)
print(f"Средняя цена товаров: {average:.0f}")