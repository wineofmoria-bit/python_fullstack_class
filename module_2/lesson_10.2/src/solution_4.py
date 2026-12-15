def choose_ad_platform(budget: float) -> str:
    if budget > 5000:
        return 'Instagram'
    elif budget > 1000:
        return 'Facebook'
    else:
        return 'Google'

while True:
    try:
        budget: float = float(input('Бюджет: ').replace(',', '.'))
        if budget > 0:
            print(choose_ad_platform(budget))

    except ValueError:
        pass