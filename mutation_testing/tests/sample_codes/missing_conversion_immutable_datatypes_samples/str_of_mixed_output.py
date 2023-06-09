import random


def maybe_integer():
    if random.randint(0, 1) == 0:
        return 1
    else:
        return 'a'


print(str(maybe_integer()))
