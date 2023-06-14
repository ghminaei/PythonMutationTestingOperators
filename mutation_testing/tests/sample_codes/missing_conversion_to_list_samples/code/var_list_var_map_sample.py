def addition(n):
    return n + n


def mapping(a):
    if a == 0:
        return map
    else:
        return None


def conversion_to_list(var):
    return list(var)


def func():
    numbers = (1, 2, 3, 4)
    print(conversion_to_list(mapping(0)(addition, numbers)))
