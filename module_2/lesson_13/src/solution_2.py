from collections.abc import Callable
from typing import Any
from functools import wraps
from time import perf_counter


def duration(func: Callable[..., Any]) -> Callable[..., Any]:
    @wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        time_start = perf_counter()
        result: Any = func(*args, **kwargs)
        print(f'Execution: {perf_counter() - time_start:.7f} seconds')
        return result
    return wrapper


@duration
def create_design(task: str) -> None:
    '''Что-то очень сложное'''
    return None


create_design('Логотип Васильевский рынок')
create_design('Макет сайта Логомашины')