groceries: list[str] = input("Введите товары: ").split(", ")
pos_1: int
pos_2: int
pos_1, pos_2 = (int(i) - 1 for i in input("Позиции для перестановки: ").split(", "))
groceries[pos_1], groceries[pos_2] = groceries[pos_2], groceries[pos_1]
print(f"На полке: {', '.join(groceries)}")