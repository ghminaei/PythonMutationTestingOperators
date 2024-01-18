import asyncio


class MyClass:
    def __init__(self):
        self.parameter = "Parameter"

    async def async_method(self):
        return "Async method executed: " + self.parameter


def func():
    my_instance = MyClass()
    result = asyncio.run(my_instance.async_method())
    return result
