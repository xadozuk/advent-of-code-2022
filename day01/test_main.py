import unittest

from main import part_1, part_2

EXAMPLE = """
1000
2000
3000

4000

5000
6000

7000
8000
9000

10000
"""


class Day01Test(unittest.TestCase):
    def test_part1_example(self):
        self.assertEqual(24_000, part_1(EXAMPLE))

    def test_part2_example(self):
        self.assertEqual(45_000, part_2(EXAMPLE))
