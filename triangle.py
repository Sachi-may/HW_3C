"""
This module provides a function to classify triangles based on side lengths.
It is designed to demonstrate static analysis and code coverage principles.
"""

def classify_triangle(side_a, side_b, side_c):
    """
    Classifies a triangle based on three side lengths (a, b, c).
    Returns a string: 'Equilateral', 'Isosceles', 'Scalene',
    'Right Scalene', 'Right Isosceles', or 'Invalid'.
    """
    # Sort sides to ensure side_c is the longest side
    side_a, side_b, side_c = sorted([side_a, side_b, side_c])

    # FIXED: Changed < to <= to correctly identify flat lines (1,2,3) as 'Invalid'
    if side_a <= 0 or side_b <= 0 or side_c <= 0 or side_a + side_b <= side_c:
        return "Invalid"

    # Equilateral check
    if side_a == side_b == side_c:
        return "Equilateral"

    # Right triangle check using Pythagorean theorem
    is_right = round(side_a**2 + side_b**2, 15) == round(side_c**2, 15)
    if is_right:
        # FIXED: Removed 'else' to satisfy Pylint R1705 (no-else-return)
        if side_a == side_b:
            return "Right Isosceles"
        return "Right Scalene"

    # Isosceles or Scalene check
    # FIXED: Used 'in' to satisfy Pylint R1714 (consider-using-in)
    if side_a in (side_b, side_c) or side_b == side_c:
        return "Isosceles"
    return "Scalene"


