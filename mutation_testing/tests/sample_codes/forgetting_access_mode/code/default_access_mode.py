def func(file_name='test.txt'):
    with open(file_name, 'r') as f:
        return f.read()
