class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age


def func():
    student = Student("John", 20)
    student.grade = 90
    return student.grade
