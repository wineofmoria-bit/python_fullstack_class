def collect_data(data_raw: str) -> str:
    data_collected: list[int] = []
    for word in data_raw.split():
        number: str = ''.join(digit for digit in word if digit.isdigit())
        if number:
            data_collected.append(int(number))

    return process_data(data_collected)


def process_data(data_collected: list[int]) -> str:
    average: float = sum(data_collected) / len(data_collected)
    return summarize_data(average)


def summarize_data(data_processed: float) -> str:
    return f'Среднее значение: {data_processed:g}'


data_raw: str = 'Данные: [1, 2, 3, 4, 5]'
print(f'Итог: {collect_data(data_raw)}')
data_raw = 'Данные: [10, 15, 5, 20]'
print(f'Итог: {collect_data(data_raw)}')