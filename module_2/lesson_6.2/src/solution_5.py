while True:
    prices: list[int] = [int(i) for i in input("Введите цены: ").split(", ")]
    pos_min: int = prices.index(min(prices))
    pos_max: int = prices.index(max(prices))
    prices[pos_min], prices[pos_max] = pos_max, pos_min
    prices: list[str] = map(str, prices)
    print(f"Новые цены: {', '.join(prices)}")