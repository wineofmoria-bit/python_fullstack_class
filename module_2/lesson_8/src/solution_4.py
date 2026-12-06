#  Ручной ввод:
# staff: tuple[tuple[str, str, str], ...] = tuple(tuple(input().split(', ')) for i in range(6))

#  Автоматический ввод:
staff: tuple[tuple[str, str, str], ...] = (
    ('Снабжение', 'Менеджер', 'Иванов'),
    ('Снабжение', 'Менеджер', 'Петров'),
    ('Дизайн', 'Иллюстратор', 'Сидоров'),
    ('Маркетинг', 'Аналитик', 'Сергеев'),
    ('Дизайн', 'Дизайнер', 'Васильев'),
    )

dep_supply: dict[str, str] = {}
dep_design: dict[str, str] = {}

for department, position, last_name in staff:
    if department == 'Снабжение':
        dep_supply[position] = last_name
    elif department == 'Дизайн':
        dep_design[position] = last_name

print(f'Снабжение: {dep_supply}')
print(f'Дизайн: {dep_design}')