from itertools import product
import unittest

from billiard.geometry import path, predict


class GeometryTests(unittest.TestCase):
    def test_default(self):
        result = predict(5, 1, 4, 3)
        self.assertEqual(result.rebounds, 21)
        self.assertEqual(result.pocket, "B")

    def test_diagonal_and_single_bounces(self):
        self.assertEqual(list(path(3, 3, 1, 1)), [(0, 0), (3, 3)])
        self.assertEqual(predict(1, 1, 1, 1), (0, 0, "C"))
        self.assertEqual(predict(2, 1, 1, 1), (0, 1, "B"))
        self.assertEqual(predict(1, 2, 1, 1), (1, 0, "D"))

    def test_contacts_match_formula(self):
        for m, n, a, b in product(range(1, 6), repeat=4):
            result = predict(m, n, a, b)
            points = list(path(m, n, a, b))
            self.assertEqual(len(points) - 2, result.rebounds)
            self.assertEqual(points[-1], {"B": (m, 0), "C": (m, n), "D": (0, n)}[result.pocket])
            for x, y in points[1:-1]:
                self.assertNotEqual(x in (0, m), y in (0, n))
            for (x, y), (xx, yy) in zip(points, points[1:]):
                self.assertEqual(abs(xx-x)*a, abs(yy-y)*b)

    def test_invalid_inputs(self):
        for x in (0, -1, 1.5):
            with self.assertRaises(ValueError):
                predict(2, 1, x, 1)
