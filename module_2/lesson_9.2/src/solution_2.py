def convert_to_hex(rgb: tuple[int, int, int]) -> str:
    return f'{rgb[0]:02X}{rgb[1]:02X}{rgb[2]:02X}'

while True:
    color_rgb: tuple[int, int, int] = tuple(int(i) for i in input('RGB: ').split(",") if i.strip().isdigit())
    
    if len(color_rgb) == 3 and all(0 <= c <= 255 for c in color_rgb):
        print(f"HEX: #{convert_to_hex(color_rgb)}")
    else:
        print('Пример ввода: 255, 0, 0')