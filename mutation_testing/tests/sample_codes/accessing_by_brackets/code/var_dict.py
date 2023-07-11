def get_dict():
    return {'key1': 'value1', 'key2': ['value2'], 'key3': 3}


def func():
    return get_dict().get('key1')
