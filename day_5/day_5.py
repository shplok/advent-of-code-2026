from collections import deque
from itertools import product
import re

#---------------------------HELPERS---------------------------#

def list_to_int(total):
    if not total:
        return 0
    return int("".join(str(_) for _ in total))

def int_to_list(value):
    return [int(i) for i in str(value)]

def append_value(total: list, value_to_append: int) -> list:
    return total + [value_to_append]

def multiply_by(total, value):
    val = list_to_int(total) * int(value)
    return int_to_list(val)

def divide_by(total, value):
    val = list_to_int(total) // int(value)
    return int_to_list(val)

def replace_instance(total, A, B):
    a_val, b_val = int(A), int(B)
    return [b_val if d == a_val else d for d in total]

def to_octal(total):
    val = list_to_int(total)
    oct_digits = oct(val)[2:]
    return [int(ch) for ch in oct_digits]

def backspace(total):
    return total[:-1] if len(total) >= 1 else []

def load_input(f):
    with open(f) as file:
        text = file.read().strip()

    tokens = re.findall(r"\[([^\]]*)\]|(\S+)", text)
    lst = [bracket_inner if bracket_inner else word for bracket_inner, word in tokens]
    return lst

def token_is_relevant(token):
    return "9" in token or bool(re.search(r"\d+->\d+", token))

def has_relevant_token(combo):
    return any(token_is_relevant(token) for token in combo)

def apply_button(digits, button):
    if button.isdigit():
        candidate = append_value(digits, int(button))
    elif button.startswith("*"):
        candidate = multiply_by(digits, button[1:])
    elif button.startswith("/"):
        candidate = divide_by(digits, button[1:])
    elif "->" in button:
        src, dst = button.split("->", 1)
        candidate = replace_instance(digits, src, dst)
    elif button == "oct":
        candidate = to_octal(digits)
    elif button == "bksp":
        candidate = backspace(digits)
    else:
        candidate = digits

    if len(candidate) > 4 or list_to_int(candidate) > 9999:
        return digits

    return candidate
    
#-------------------------------------------------------------#

def fancy_microwave(input_tokens):
    reachable = {0}
    for r in range(1, 4):
        for seq in product(input_tokens, repeat=r):
            screen = [0]
            for button in seq:
                screen = apply_button(screen, button)
            reachable.add(list_to_int(screen))
    return sum(reachable)

def fancy_microwave_part2(input_tokens):
    start = (0,)
    visited = {start}
    queue = deque([start])
    reachable_values = {0}

    while queue:
        state = queue.popleft()
        current_digits = list(state)

        for button in input_tokens:
            next_digits = apply_button(current_digits, button)
            next_state = tuple(next_digits)

            if next_state not in visited:
                visited.add(next_state) # type: ignore
                queue.append(next_state) # type: ignore
                reachable_values.add(list_to_int(next_digits))

    return sum(reachable_values)


def main():
    inputL = load_input("input.txt")
    print(fancy_microwave(inputL))
    print(fancy_microwave_part2(inputL))

if __name__ == '__main__':
    main()