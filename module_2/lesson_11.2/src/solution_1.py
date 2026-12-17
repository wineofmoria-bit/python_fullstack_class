def sum_sales_with_for(sales: list[int]) -> int:
    sales_sum: int = 0
    for sale in sales:
        sales_sum += sale
    return sales_sum

sales: list[int] = [100, 200, 300]
print('Сумма продаж:', end=' ')
print(*sales, sep='+', end=f'={sum_sales_with_for(sales)}\n')

sales = [15, 23, 39, 50]
print('Сумма продаж:', end=' ')
print(*sales, sep='+', end=f'={sum_sales_with_for(sales)}\n')