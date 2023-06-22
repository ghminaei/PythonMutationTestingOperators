def log_to_file(file_name, content):
    with open(file_name, 'a') as f:
        f.write(content)


def func():
    for i in range(3):
        log_to_file('test.txt', str(i) + '\n')
