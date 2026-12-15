def calculate_discount(prices: list[int]) -> list[int]:
    prices_count: int = len(prices)
    prices_discounted: list[int] = [prices[0]]

    def discounting(i: int) -> list[int]:
        i += 1
        if prices_count > i:
            prices_discounted.append(int(prices[i] - 0.1 * prices[i - 1]))
            return discounting(i)
        return prices_discounted
    
    return discounting(0)

prices: list[int] = [1000, 2000, 3000, 5000, 10000, 15000]
print(*calculate_discount(prices), sep=', ')
prices = [100, 200, 300, 400]
print(*calculate_discount(prices), sep=', ')
prices = [50, 100]
print(*calculate_discount(prices), sep=', ')