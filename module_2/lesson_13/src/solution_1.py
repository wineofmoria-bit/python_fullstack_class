from collections.abc import Callable
from functools import wraps


def logging(func: Callable[..., None]) -> Callable[..., None]:
    @wraps(func)
    def wrapper(*args: int | str) -> None:
        print(f'Цена на {args[0]} изменилась!', end=" ")
        func(*args)
    return wrapper


@logging
def change_price(item: str, price_old: int, price_new: int) -> None:
    print(f'{price_old} > {price_new}')


change_price('Кресло', 5000, 4500)
change_price('Стол', 8000, 7600)