import unittest

from longest_valid_parentheses import longest_valid_parentheses


class LongestValidParenthesesTests(unittest.TestCase):
    def test_examples_and_edge_cases(self) -> None:
        test_cases = [
            ("(()", 2),
            (")()())", 4),
            ("", 0),
            ("()(())", 6),
            ("(((", 0),
            (")", 0),
            ("()()", 4),
        ]

        for parentheses, expected in test_cases:
            with self.subTest(parentheses=parentheses):
                self.assertEqual(longest_valid_parentheses(parentheses), expected)


if __name__ == "__main__":
    unittest.main()
