import unittest

from ..code.emoji_encoding import func


class TestEmojiEncoding(unittest.TestCase):
    def test_emoji_encoding(self):
        self.assertEqual(func(), 255)
