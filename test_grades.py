import unittest
from grades import average, student_status


class TestAverage(unittest.TestCase):

    def test_normal(self):
        self.assertEqual(average([80, 90, 70]), 80)

    def test_boundaries(self):
        self.assertEqual(average([0, 100]), 50)

    def test_empty(self):
        with self.assertRaises(ValueError):
            average([])

    def test_invalid(self):
        for x in [-1, 101, float('nan'), float('inf')]:
            with self.assertRaises(ValueError):
                average([x])


class TestStudentStatus(unittest.TestCase):

    def test_approved(self):
        self.assertEqual(student_status([80, 90, 70]), "Approved")

    def test_recovery(self):
        self.assertEqual(student_status([40, 50, 60]), "Recovery")

    def test_passing_boundary(self):
        self.assertEqual(student_status([60]), "Approved")


if __name__ == '__main__':
    unittest.main()