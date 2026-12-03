import unittest
from example2.src.calculator import sum, substract, multiply, divide


class CalculatorTests(unittest.TestCase):

    def test_sum_two_numbers(self):
        assert sum(2, 3) == 5
    
    def test_substract_two_numbers(self):
        assert substract(10, 7) == 3
    
    def test_multiply_two_numbers(self):
        assert multiply(3, 2) == 6
    
    def test_divide_two_numbers(self):
        result = divide(10, 2)
        expected = 5
        assert result == expected


if __name__ == "__main__":
    unittest.main()