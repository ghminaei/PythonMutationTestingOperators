def func():
    mode = 'w'
    with open('test.txt', mode) as f:
        f.write('Hello, world!')
