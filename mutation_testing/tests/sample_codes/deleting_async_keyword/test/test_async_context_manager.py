import unittest
import asyncio

from mutation_testing.tests.sample_codes.deleting_async_keyword.code.async_context_manager import MyAsyncContextManager


class TestAsyncContextManager(unittest.TestCase):
    def test_async_context_manager(self):
        async def use_context_manager():
            async with MyAsyncContextManager() as manager:
                await asyncio.sleep(1)
                print("Inside async context")

        asyncio.run(use_context_manager())
