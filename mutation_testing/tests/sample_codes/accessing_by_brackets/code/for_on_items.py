def func():
    my_dict = {'key1': 'value1', 'key2': ['value2'], 'key3': 3}
    values = []
    for key in my_dict:
        values.append(my_dict.get(key))

    return values
