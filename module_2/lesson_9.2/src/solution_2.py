def convert_to_hex(RGB: tuple[int, int, int]) -> str:
    return f'{RGB[0]:02X}{RGB[1]:02X}{RGB[2]:02X}'

while True:
    color_rgb: tuple[int, int, int] = tuple(int(i) for i in input('RGB: ').split(",") if i.strip().isdigit())
    
    if len(color_rgb) == 3 and all(0 <= c <= 255 for c in color_rgb):
        print(f"HEX: #{convert_to_hex(color_rgb)}")
    else:
        print('Пример ввода: 255, 0, 0')