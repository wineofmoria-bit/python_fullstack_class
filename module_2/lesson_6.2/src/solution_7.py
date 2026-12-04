groceries: list[str] = input("Введите товары через запятую: ").split(", ")
groceries.pop(int(input("Позиция для удаления товара: ")) - 1)
print(f"Товары на полке: {', '.join(groceries)}")