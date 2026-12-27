prices_raw: list[int] = [99, 150, 200, 349, 501]


def price_rounder(prices: list[int]) -> list[int]:
    return [round(num, -2)
            for num in filter(lambda price: price % 100 != 0, prices)]


print(price_rounder(prices_raw))