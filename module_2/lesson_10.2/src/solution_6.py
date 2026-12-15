def find_max_price(prices: list[float]) -> float:
    prices_count: int = len(prices)
    
    def max_price_select(n: int, max_price: float) -> float:
        if prices_count > n:
            if max_price < prices[n]:
                max_price = prices[n]
            n += 1
            return max_price_select(n, max_price)
        return max_price

    return max_price_select(1, prices[0])

# Автоматический ввод:
prices: list[int] = [15, 7, 9]
print(f'{find_max_price(prices):g}')
prices: list[int] = [1, 10, 20, 5]
print(f'{find_max_price(prices):g}')
prices: list[int] = [25, 25, 25]
print(f'{find_max_price(prices):g}')
prices: list[int] = [10, 8, 12]
print(f'{find_max_price(prices):g}')

# Ручной ввод:
# while True:
#     try:
#         prices: list[float] = [float(i) for i in input().replace(',', ' ').split()]
#         if prices:
#             print(f'{find_max_price(prices):g}')
#     except ValueError:
#         pass