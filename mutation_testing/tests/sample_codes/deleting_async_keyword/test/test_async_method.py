import unittest
import asyncio

from mutation_testing.tests.sample_codes.deleting_async_keyword.code.async_method import MyClass


class TestAsyncMethod(unittest.TestCase):
    def test_async_method(self):
        my_instance = MyClass()
        result = asyncio.run(my_instance.async_method())
        self.assertEqual(result, "Async method executed: Parameter")
