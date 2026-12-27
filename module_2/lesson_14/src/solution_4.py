from collections.abc import Generator


def fibonacci_generator() -> Generator[int, None, None]:
    a: int = 0
    b: int = 1
    while True:
        yield a
        a, b = b, a + b


print(fibonacci_generator())