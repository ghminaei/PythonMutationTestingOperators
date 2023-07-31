import unittest

from mutation_testing.tests.sample_codes.forgetting_encoding.code.emoji_encoding import func


class TestEmojiEncoding(unittest.TestCase):
    def test_emoji_encoding(self):
        self.assertEqual(func(), 255)
