def func(file_name='test.txt'):
    with open(file_name, 'rb') as f:
        return f.read()
