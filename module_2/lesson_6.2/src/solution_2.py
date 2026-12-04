# Решение, соответствующее описанию задачи:
# while True:
#     prices: list[int] = [int(i) for i in input("Введите цены: ").split(", ")]
#     odd_prices: list[str] = [str(i) for i in prices if i % 2 != 0]
#     print(f"Цены без скидки: {', '.join(odd_prices)}")

# Решение, соответствующее выводу задачи:    
while True:
    prices: list[str] = input("Введите цены: ").split(", ")
    print(f"Цены без скидки: {', '.join(prices[1::2])}")