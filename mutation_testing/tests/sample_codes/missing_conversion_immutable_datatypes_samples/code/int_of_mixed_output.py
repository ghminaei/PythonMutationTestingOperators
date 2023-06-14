import random


def maybe_generate_string_of_numbers():
    if random.randint(0, 1) == 0:
        return "abc"
    else:
        return "123"


def func():
    print(int(maybe_generate_string_of_numbers()))
