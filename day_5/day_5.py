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
    total.append(value_to_append)
    return total

def multiply_by(total, value):
    val = list_to_int(total) * int(value)
    return int_to_list(val)

def divide_by(total, value):
    val = list_to_int(total) // int(value)
    return int_to_list(val)

def replace_instance(total, A, B):
    a_val, b_val = int(A), int(B)
    for num in range(len(total)):
        if total[num] == a_val:
            total[num] = b_val
    return total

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
        return append_value(digits, int(button))
    if button.startswith("*"):
        return multiply_by(digits, button[1:])
    if button.startswith("/"):
        return divide_by(digits, button[1:])
    if "->" in button:
        src, dst = button.split("->", 1)
        return replace_instance(digits, src, dst)
    if button == "oct":
        return to_octal(digits)
    if button == "bksp":
        return backspace(digits)
    return digits
    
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


def main():
    inputL = load_input("input.txt")
    print(fancy_microwave(inputL))

if __name__ == '__main__':
    main()