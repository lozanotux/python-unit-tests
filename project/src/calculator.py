# Class to try doctest library in python.
# You can run the tests with the command:
# python -m doctest project/src/calculator.py
def sum(a, b):
    """
    >>> sum(2, 3)
    5
    """
    return a + b


def substract(a, b):
    """
    >>> substract(5, 3)
    2
    """
    return a - b


def multiply(a, b):
    """
    >>> multiply(2, 3)
    6
    """
    return a * b


def divide(a, b):
    """
    >>> divide(6, 2)
    3.0

    >>> divide(6, 0)
    Traceback (most recent call last):
    ValueError: Division by zero is not allowed
    """
    if b == 0:
        raise ValueError("Division by zero is not allowed")
    return a / b
