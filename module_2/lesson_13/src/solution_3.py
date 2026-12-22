from collections.abc import Callable
from functools import wraps


def cache_check(func: Callable[[str, str], int]) -> Callable[[str, str], str]:
    prices_cache: dict[tuple[str, str], int] = {}
    @wraps(func)
    def wrapper(task: str, customer: str) -> str:
        if (task, customer) in prices_cache:
            price: int = prices_cache[(task, customer)]
            source: str = 'Загрузили из кеша'
        else:
            price = func(task, customer)
            source = 'Посчитали цену'
            prices_cache[(task, customer)] = price
        return f'{source}: {price}'
    return wrapper


@cache_check
def calculate_project_cost(task: str, customer: str) -> int:
    return 3000


print(calculate_project_cost('Логотип', 'малый бизнес'))
print(calculate_project_cost('Логотип', 'малый бизнес'))