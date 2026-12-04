groceries: list[str] = input("Введите товары через запятую: ").split(", ")
groceries.insert(int(input("Позиция для нового товара: ")), input("Введите новый товар: "))
print(f"Товары на полке: {', '.join(groceries)}")