def track_low_stock_with_for(stocks: dict[str, int], quantity_min: int) -> None:
    print('Низкий запас:')
    for product, quantity in stocks.items():
        if quantity < quantity_min:
            print(f'{product} — {quantity}')

goods: dict[str, int] = {'apples': 50, 'bananas': 10, 'cherries': 3}
quantity_min: int = 15
track_low_stock_with_for(goods, quantity_min)