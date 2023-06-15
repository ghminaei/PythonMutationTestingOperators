import random


def maybe_integer():
    if random.choice([0, 1]) == 0:
        return 1
    else:
        return 'a'


def func():
    return str(maybe_integer())
