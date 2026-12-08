import unittest

import numpy as np

from solution import (
    make_table,
    matrix_multiply,
    matrix_vector_product,
    point_distance,
    rectangle,
    replace_rectangle,
    solve_system,
    tensor_channel_mean,
    transpose_matrix,
)


class SolutionTests(unittest.TestCase):
    def test_make_table(self):
        self.assertEqual(make_table(2, 3), [[0, 1, 2], [3, 4, 5]])
        self.assertEqual(make_table(3, 1), [[0], [1], [2]])
        self.assertEqual(make_table(0, 3), [])
        self.assertEqual(make_table(2, 0), [[], []])

    def test_rectangle(self):
        matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
        self.assertEqual(rectangle(matrix, 0, 2, 1, 3), [[2, 3], [5, 6]])
        self.assertEqual(rectangle([[1, 2], [3, 4]], 1, 2, 0, 2), [[3, 4]])
        self.assertEqual(rectangle(matrix, -2, 10, -2, 10), [[5, 6], [8, 9]])
        self.assertEqual(rectangle(matrix, 1, 1, 0, 2), [])

    def test_replace_rectangle_preserves_input(self):
        matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
        result = replace_rectangle(matrix, 1, 3, 1, 3, 0)
        self.assertEqual(result, [[1, 2, 3], [4, 0, 0], [7, 0, 0]])
        result[0][0] = 100
        self.assertEqual(matrix, [[1, 2, 3], [4, 5, 6], [7, 8, 9]])
        self.assertEqual(
            replace_rectangle([[1, 2], [3, 4]], 0, 1, 0, 2, -1),
            [[-1, -1], [3, 4]],
        )

    def test_fractional_replacement(self):
        self.assertEqual(replace_rectangle([[1, 2]], 0, 1, 0, 1, 0.5), [[0.5, 2]])

    def test_matrix_vector_product(self):
        self.assertEqual(matrix_vector_product([[2, 1], [0, 3]], [4, -1]), [7, -3])
        self.assertEqual(matrix_vector_product([[1, 2, 3]], [1, 0, 2]), [7])

    def test_matrix_multiply(self):
        self.assertEqual(
            matrix_multiply([[1, 2], [3, 4]], [[5, 6], [7, 8]]),
            [[19, 22], [43, 50]],
        )
        self.assertEqual(matrix_multiply([[1, 2, 3]], [[1], [0], [2]]), [[7]])

    def test_transpose(self):
        self.assertEqual(transpose_matrix([[1, 2, 3], [4, 5, 6]]), [[1, 4], [2, 5], [3, 6]])
        self.assertEqual(transpose_matrix([[1], [2]]), [[1, 2]])

    def test_solve_system_and_rounding(self):
        self.assertEqual(solve_system([[2, 1], [1, -1]], [7, 1]), [2.666667, 1.666667])
        self.assertEqual(solve_system([[3]], [1]), [0.333333])
        self.assertEqual(solve_system([[1, 0], [0, 1]], [0, -2]), [0, -2])

    def test_singular_system(self):
        with self.assertRaises(np.linalg.LinAlgError):
            solve_system([[1, 2], [2, 4]], [3, 6])

    def test_tensor_last_axis(self):
        self.assertEqual(
            tensor_channel_mean([[[1, 2, 6], [2, 4, 9]], [[0, 0, 0], [3, 6, 9]]]),
            [[3, 5], [0, 6]],
        )
        self.assertEqual(tensor_channel_mean([[[[1, 3], [4, 8]]]]), [[[2, 6]]])
        self.assertEqual(tensor_channel_mean([[1, 2], [3, 4]]), [1.5, 3.5])

    def test_distance_and_rounding(self):
        self.assertEqual(point_distance([0, 0], [3, 4]), 5.0)
        self.assertEqual(point_distance([0, 0], [1, 1]), 1.414214)
        self.assertEqual(point_distance([1, 2, 3], [1, 2, 3]), 0.0)
        self.assertEqual(point_distance([-1.5], [1.5]), 3.0)
        self.assertIs(type(point_distance([0], [1])), float)


if __name__ == "__main__":
    unittest.main()
