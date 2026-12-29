import unittest

from ant import Ant, certify_translation, lag


class TestAnt(unittest.TestCase):
    def test_first_steps(self):
        a = Ant()
        self.assertEqual([a.step() for _ in range(4)], [0, 0, 0, 0])
        self.assertEqual(a.pos, (0, 0))
        self.assertEqual(a.direction, (0, 1))
        self.assertEqual(a.black, {(0, 0), (1, 0), (1, -1), (0, -1)})
        self.assertEqual(a.step(), 1)
        self.assertEqual(a.pos, (-1, 0))

    def test_inverse(self):
        a = Ant({(0, 0), (3, 1), (-2, 1)}, (0, 0), (0, 1))
        initial = a.copy()
        colors = [a.step() for _ in range(2000)]
        self.assertEqual([a.inverse() for _ in range(2000)], colors[::-1])
        self.assertEqual(a, initial)

    def test_lag(self):
        self.assertEqual(lag((1, 3), (-3, 7), (-2, 2)), 2)
        self.assertEqual(lag((1, 3), (3, 1), (-2, 2)), -1)
        self.assertIsNone(lag((1, 3), (3, 3), (-2, 2)))

    def test_highway_certificate(self):
        a = Ant()
        a.run(12000)
        initial = a.copy()
        proof = certify_translation(a, 104)
        self.assertTrue(proof["certified"])
        self.assertEqual(proof["primitive_color_period"], 104)
        self.assertEqual(tuple(map(abs, proof["displacement"])), (2, 2))
        self.assertEqual(a, initial)

    def test_reject_initial_nonhighway(self):
        with self.assertRaises(ValueError):
            certify_translation(Ant(), 104)


if __name__ == "__main__":
    unittest.main()
