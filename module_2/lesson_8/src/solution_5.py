while True:
    shop_1: set[str] = set(input("Первый магазин: ").split(", "))
    shop_2: set[str] = set(input("Второй магазин: ").split(", "))
    print(f"Только в первом магазине: {', '.join(shop_1 - shop_2)}")
    print(f"Только во втором магазине: {', '.join(shop_2 - shop_1)}")