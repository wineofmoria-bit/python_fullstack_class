from collections.abc import Callable
from functools import wraps


def authentication(func: Callable[[], str]) -> Callable[[str, str], str]:
    @wraps(func)
    def wrapper(login: str, password: str) -> str:
        if login == 'Роман' and password == 'correctpassword':
            return func()
        else:
            return 'В доступе отказано!'
    return wrapper


@authentication
def access_client_data() -> str:
    return 'Доступ получен. Данные: ...'


print(access_client_data('Роман', 'correctpassword'))
print(access_client_data('Олег', 'incorrectpassword'))