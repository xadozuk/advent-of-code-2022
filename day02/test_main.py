import unittest

from main import part_1, part_2

EXAMPLE = """\
A Y
B X
C Z
"""


class Day01Test(unittest.TestCase):
    def test_part1_example(self):
        self.assertEqual(15, part_1(EXAMPLE))

    def test_part2_example(self):
        self.assertEqual(12, part_2(EXAMPLE))
