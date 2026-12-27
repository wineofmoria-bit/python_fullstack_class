from collections.abc import Iterable, Generator


def generate_report(content: Iterable[str]) -> Generator[str, None, None]:
    return (page for page in content)


report: list[str] = ["Стр. 1", "Стр. 2", "Стр. 3"]
print(generate_report(report))