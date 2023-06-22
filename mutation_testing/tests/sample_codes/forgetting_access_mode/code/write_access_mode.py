def func(file_name='test.txt'):
    with open(file_name, 'a') as f:
        f.write('Hello, world!')
