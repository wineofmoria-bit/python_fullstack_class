def discount(price: float, visits: int) -> float:
    if visits >= 20:
        return price * 0.8
    elif visits >= 10:
        return price * 0.9
    else:
        return price

while True:
    try:        
        price: float = float(input('Цена: '))
        if price <= 0:
            print('Don’t joke me, Tony.')
            continue

        visits: int = int(input('Посещений: '))
        if visits < 0:
            print('Don’t joke me, Tony.')
            continue

        print(f"Итоговая цена: {discount(price, visits):.0f}")

    except ValueError:
        pass