while True:
    staff: list[str] = input("Введите сотрудников: ").split(", ")
    print(f"Всего сотрудников: {len(staff)}")