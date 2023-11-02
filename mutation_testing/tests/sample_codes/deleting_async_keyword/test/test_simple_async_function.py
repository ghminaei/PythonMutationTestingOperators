import unittest
import asyncio

from mutation_testing.tests.sample_codes.deleting_async_keyword.code.simple_async_function import func


class TestAsyncFunction(unittest.TestCase):
    def test_async_function(self):
        result = asyncio.run(func())
        self.assertEqual(result, "Async function executed")
