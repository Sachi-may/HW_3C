import unittest
from triangle import classify_triangle

class TestTriangle(unittest.TestCase):

    def test_equilateral(self):
        self.assertEqual(classify_triangle(10, 10, 10), "Equilateral")

    def test_isosceles(self):
        self.assertEqual(classify_triangle(5, 5, 8), "Isosceles")
        self.assertEqual(classify_triangle(8, 5, 5), "Isosceles")

    def test_scalene(self):
        self.assertEqual(classify_triangle(10, 11, 12), "Scalene")

    def test_right_scalene(self):
        self.assertEqual(classify_triangle(3, 4, 5), "Right Scalene")
        self.assertEqual(classify_triangle(5, 3, 4), "Right Scalene")  

    def test_right_isosceles(self):
        self.assertEqual(classify_triangle(1, 1, 2**0.5), "Right Isosceles")

    def test_invalid_triangle_inequality(self):
        self.assertEqual(classify_triangle(1, 2, 3), "Invalid")
        self.assertEqual(classify_triangle(1, 1, 10), "Invalid")
        self.assertEqual(classify_triangle(2, 2, 4), "Invalid")  

    def test_invalid_non_positive_sides(self):
        self.assertEqual(classify_triangle(0, 4, 5), "Invalid")
        self.assertEqual(classify_triangle(-1, 2, 2), "Invalid")

if __name__ == "__main__":
    print("starting_test")
    unittest.main()