prices: list[int] = [int(i) for i in input("Введите цены: ").split(", ")]
prices_sorted: list[str] = [str(prices.pop(prices.index(max(prices)))) for _ in range(len(prices))]

print(f"Отсортированные цены: {', '.join(prices_sorted)}")

# или использовать метод sort