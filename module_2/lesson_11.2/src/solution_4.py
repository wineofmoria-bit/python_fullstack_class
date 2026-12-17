METERS_TO_FEET: float = 3.28084

def convert_units_with_while(values: list[int], measure: str) -> None:
    i: int = -len(values)
    
    while i < 0:
        print(f'{values[i]} meter(s) = {values[i] * METERS_TO_FEET} foot(feet)')
        i += 1
            
values: list[int] = [1, 2]
measure: str = 'meters'

convert_units_with_while(values, measure)