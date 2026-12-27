def categorize_goods(goods: list[tuple[str, str]]) -> dict[str, int]:
    categorized_goods: dict[str, int] = {}
    list(map(lambda product_record:
             categorized_goods.update({
                 product_record[1]: categorized_goods.get(product_record[1], 0) + 1}),
             goods))

    return categorized_goods


goods_list: list[tuple[str, str]] = [('Рубашка', 'Одежда'), ('Кружка', 'Посуда')]
print(categorize_goods(goods_list))
goods_list: list[tuple[str, str]] = [('Рубашка', 'Одежда'), ('Штаны', 'Одежда'), ('Кружка', 'Посуда')]
print(categorize_goods(goods_list))
goods_list: list[tuple[str, str]] = [('Ручка', 'Канцелярия'), ('Тетрадь', 'Канцелярия'), ('Кружка', 'Посуда'), ('Стул', 'Мебель')]
print(categorize_goods(goods_list))