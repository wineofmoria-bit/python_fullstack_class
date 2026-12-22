from collections.abc import Callable
from functools import wraps


def type_checker(func: Callable[..., str]) -> Callable[[str, int], str]:
    @wraps(func)
    def wrapper(*args) -> str:
        if len(args) != 2:
            return 'Ошибка: должно быть два аргумента!'
        elif type(args[0]) != str:
            return 'Ошибка: первый аргумент не строка!'
        elif type(args[1]) != int:
            return 'Ошибка: второй аргумент не число!'
        else:
            return func(*args)
    return wrapper


@type_checker
def estimate_time(project: str, tasks: int) -> str:
    return 'Estimated time calculated successfully.'


print(estimate_time('Веб-сайт', 'пять'))
print(estimate_time('Визитка', 10))
print(estimate_time(435, 10))
print(estimate_time('Визитка', 10, 88))