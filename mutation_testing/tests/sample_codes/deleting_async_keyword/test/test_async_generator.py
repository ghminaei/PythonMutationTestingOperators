import unittest
import asyncio

from mutation_testing.tests.sample_codes.deleting_async_keyword.code.async_generator import async_generator


class TestAsyncGenerator(unittest.TestCase):
    def test_async_generator(self):
        async def get_items():
            items = []
            async for item in async_generator():
                items.append(item)
            return items

        result = asyncio.run(get_items())
        self.assertEqual(result, ["Item 0", "Item 1", "Item 2"])
