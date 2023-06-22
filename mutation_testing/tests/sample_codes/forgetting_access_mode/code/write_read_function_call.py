def write_to_file(file_name, content):
    file = open(file_name, 'w')
    file.write(content)
    file.close()


def read_from_file(file_name):
    file = open(file_name, 'r')
    content = file.read()
    file.close()
    return content


def func(file_name='test.txt'):
    write_to_file(file_name, 'Hello, world!')
    return read_from_file(file_name)
