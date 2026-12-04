while True:
    products: list[str] = input("Введите товары через запятую: ").split(", ")
    print(f"В товарах есть молоко: {('Молоко' in products) or ('молоко' in products)}")