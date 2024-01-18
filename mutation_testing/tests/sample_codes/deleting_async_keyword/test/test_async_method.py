import unittest

from mutation_testing.tests.sample_codes.deleting_async_keyword.code.async_method import func


class TestAsyncMethod(unittest.TestCase):
    def test_async_method(self):
        result = func()
        self.assertEqual(result, "Async method executed: Parameter")
