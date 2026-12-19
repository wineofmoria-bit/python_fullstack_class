from collections.abc import Callable


def filter_data(
    data: list[int],
    filter_func: Callable[[int], bool]
) -> list[int]:
    return [i for i in data if filter_func(i)]


data_sets: list[tuple[list[int], Callable[[int], bool]]] = [
    ([10, 23, 35, 47], lambda x: x % 2 != 0),
    ([5, 7, 8, 10], lambda y: y > 7),
    ([1, 2, 3, 5, 6], lambda z: z < 5),
    ([10, 20, 30, 40, 50], lambda w: w % 40 == 0)
]

for data, filter_func in data_sets:
    filtered_data: list[int] = filter_data(data, filter_func)
    print(f'Отфильтрованные данные: {filtered_data}')