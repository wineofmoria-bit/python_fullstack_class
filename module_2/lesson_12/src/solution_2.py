from collections.abc import Callable

type Order = dict[str, int | list[str]]


def check_order(order: Order) -> Order | None:
    if order['items']:
        return order
    return None


def package_order(order_checked: Order) -> str:
    return f'Упакован заказ {order_checked["id"]}'


def send_order(
    fun_check: Callable[[Order], Order | None],
    fun_package: Callable[[Order], str],
    order: Order
) -> str:
    order_check: Order | None = fun_check(order)
    result: str

    if order_check:
        result = fun_package(order_check)
    else:
        result = f'Заказ {order["id"]} пуст'

    return f'Отправка: {result}'


order1: Order = {'id': 1, 'items': ['book', 'pen']}
order2: Order = {'id': 2, 'items': []}

print(send_order(check_order, package_order, order1))
print(send_order(check_order, package_order, order2))
