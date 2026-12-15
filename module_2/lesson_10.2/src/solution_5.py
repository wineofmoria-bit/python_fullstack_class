def analyze_ad_efficiency(clicks: int, shows: int, views: int) -> str:
    if shows == 0:
        return 'Неопределенная'

    ctr: float = clicks / shows
        
    if ctr < 0.01 and views > shows:
        return 'Недооцененная'
    elif 0.01 <= ctr < 0.05:
        return 'Низкая'
    elif 0.05 <= ctr <= 0.1 and views > clicks:
        return 'Средняя'
    elif ctr > 0.1:
        return 'Высокая'
    else:
        return 'Неопределенная'

# Автоввод
# print(f'Клики, показы, просмотры: {analyze_ad_efficiency(50, 10000, 15000)}')
# print(f'Клики, показы, просмотры: {analyze_ad_efficiency(200, 10000, 5000)}')
# print(f'Клики, показы, просмотры: {analyze_ad_efficiency(700, 10000, 800)}')
# print(f'Клики, показы, просмотры: {analyze_ad_efficiency(1200, 10000, 1000)}')
# print(f'Клики, показы, просмотры: {analyze_ad_efficiency(500, 10000, 200)}')

# Ручной ввод
def input_filter(input_string: str) -> int:
    value: int = -1

    while value < 0:
        try:
            value = int(input(input_string))
        except ValueError:
            pass

    return value


while True:
    clicks: int = input_filter('Клики: ')
    shows: int = input_filter('Показы: ')
    views: int = input_filter('Просмотры: ')
        
    print(analyze_ad_efficiency(clicks, shows, views))