def count_specific_items_with_while(goods: list[str], item: str) -> int:
    i: int = len(goods)
    item_count: int = 0

    while i > 0:
        i -= 1
        while goods[i] == item:
            item_count += 1
            break

    return item_count

goods: list[str] = ['fruit', 'toy', 'fruit', 'toy']
item: str = 'toy'
print(f"Количество '{item}': {count_specific_items_with_while(goods, item)}")

goods = ['clothes', 'clothes', 'clothes']
item = 'clothes'
print(f"Количество '{item}': {count_specific_items_with_while(goods, item)}")