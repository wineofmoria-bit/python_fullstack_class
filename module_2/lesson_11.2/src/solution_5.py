def sales_schedule_with_range(days_qty: int) -> None:
    print(f'Дни распродаж: {list(range(3, days_qty + 1, 3))}')

while True:
    try:
        days_qty: int = int(input())
        if 28 <= days_qty <= 31:
            sales_schedule_with_range(days_qty)
        else:
            print('Введите количество дней в месяце (28–31):')
    except ValueError:
        print('Введите количество дней в месяце (28–31):')