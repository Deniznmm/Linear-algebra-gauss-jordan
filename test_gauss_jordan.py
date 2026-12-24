"""Run with: python -m unittest"""
import unittest

from gauss_jordan import inverse, parse_number, rank, solve_system


class GaussJordanTests(unittest.TestCase):
    def assertVectorAlmostEqual(self, actual, expected):
        self.assertEqual(len(actual), len(expected))
        for a, e in zip(actual, expected):
            self.assertAlmostEqual(a, e)

    def test_unique_solution(self):
        x = solve_system([[1, 1, 1], [0, 2, 5], [2, 5, -1]], [6, -4, 27], verbose=False)
        self.assertVectorAlmostEqual(x, [5, 3, -2])

    def test_zero_first_pivot_needs_row_swap(self):
        x = solve_system([[0, 1], [1, 0]], [2, 3], verbose=False)
        self.assertVectorAlmostEqual(x, [3, 2])

    def test_inconsistent_system(self):
        self.assertIsNone(solve_system([[1, 1], [2, 2]], [1, 3], verbose=False))

    def test_inverse(self):
        inv = inverse([[2, 1], [5, 3]], verbose=False)
        self.assertVectorAlmostEqual(inv[0], [3, -1])
        self.assertVectorAlmostEqual(inv[1], [-5, 2])

    def test_singular_and_non_square_have_no_inverse(self):
        self.assertIsNone(inverse([[1, 2], [2, 4]], verbose=False))
        self.assertIsNone(inverse([[1, 2, 3], [4, 5, 6]], verbose=False))

    def test_rank(self):
        self.assertEqual(rank([[1, 2], [2, 4]]), 1)
        self.assertEqual(rank([[1, 0], [0, 1]]), 2)

    def test_parse_fraction(self):
        self.assertAlmostEqual(parse_number("3/4"), 0.75)


if __name__ == "__main__":
    unittest.main()
