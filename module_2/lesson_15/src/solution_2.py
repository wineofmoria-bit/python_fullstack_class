type Stock = dict[str, dict[str, int]]


def update_stock(item: str, quantity: int, stock: Stock) -> None:
    if item in stock:
        stock[item]['quantity'] += quantity
    else:
        stock[item] = {'quantity': quantity}


def get_item_quantity(item_name: str, stock: Stock) -> int:
    return stock[item_name]['quantity']


def remove_item(item: str, stock: Stock) -> None:
    if item in stock:
        del stock[item]


stock: Stock = {}

update_stock('Apple', 50, stock)
update_stock('Banana', 30, stock)
update_stock('Coffee', 20, stock)

print(get_item_quantity('Apple', stock))

remove_item('Banana', stock)

print(stock)
