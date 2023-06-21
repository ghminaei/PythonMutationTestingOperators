def func(file_name='test.txt'):
    with open(file_name, 'w') as f:
        f.write('Hello, world!')
