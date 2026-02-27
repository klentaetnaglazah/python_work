def create_phone_number(lst: list) -> str:
    lst_in_str = ''
    for num in lst:
        lst_in_str += str(num)
    return f'({lst_in_str[0:3]}) {lst_in_str[3:6]}-{lst_in_str[6:]}'

def duplicate_encode(text: str) -> str:
    result = ''
    text_lower = text.lower()
    for char in text_lower:
        count = 0
        for sub_char in text_lower:
            if sub_char == char:
                count += 1
        if count == 1:
            result += '('
        else:
            result += ')'
    return result

def is_valid_walk(walk: list) -> bool:
    if len(walk) > 10:
        return False
    north_south = 0
    east_west = 0
    for dir in walk:
        if dir == 'n':
            north_south += 1
        elif dir == 's':
            north_south -= 1
        elif dir == 'e':
            east_west += 1
        elif dir == 'w':
            east_west -= 1
    if north_south == 0 and east_west == 0:
        return True
    return False

def move_zeros(lst: list) -> list:
    zero_count = 0
    other = []
    for num in lst:
        if num != 0:
            other.append(num)
        else:
            zero_count += 1
    return other + [0] * zero_count

def find_uniq(lst: list):
    result = 0
    number_to_check = lst[0]
    for num in lst:
        if num != number_to_check:
            result += num
    return result
