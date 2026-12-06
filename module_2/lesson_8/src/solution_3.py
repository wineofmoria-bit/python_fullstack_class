pricelist: dict[str, int] = {'Яблоко': 100, 'Банан': 80, 'Кофе': 250, 'Чай': 150}

min_item: str = min(pricelist, key=pricelist.get)
max_item: str = max(pricelist, key=pricelist.get)

print(f"Самый дешевый: {min_item} - {pricelist[min_item]} руб.")
print(f"Самый дорогой: {max_item} - {pricelist[max_item]} руб.")