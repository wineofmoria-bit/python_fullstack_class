def get_theme(hour: int) -> str:
    if hour >= 18 or hour < 6:
        return "Темный"
    else:
        return "Светлый"

while True:
    try:
        time: int = int(input('Текущее время: '))
        if time < 0 or time > 23:
            continue
        
        print(f'Цвет фона: {get_theme(time)}')
    
    except ValueError:
        pass