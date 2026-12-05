while True:
    reverce: list[str] = [word[::-1] for word in input("Введите строку: ").split()]
    print(f"{' '.join(reverce)}")