import random


def get_mode():
    return random.choice(['r', 'w', 'a', 'r+', 'w+', 'a+'])


def func():
    mode = get_mode()
    f = open('test.txt', mode)
    if mode in ['r', 'r+']:
        return 'read from file'
    elif mode in ['w', 'w+', 'a', 'a+']:
        f.write('Hello, world!')
        f.close()
        return 'wrote to file'

