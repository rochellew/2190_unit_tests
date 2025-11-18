import pytest
from calculator import *
def test_add_positive_numbers():
    assert add(5,3) == 8

def test_add_negative_numbers():
    assert add(-10, -10) == -20

def test_subtract_numbers():
    assert subtract(10, 5) == 5

def test_multiply_numbers():
    assert multiply(3, 4) == 12

def test_divide_numbers():
    assert divide(15,5) == 3

def test_divide_by_zero():
    # we need to assert that a ValueError is thrown
    with pytest.raises(ZeroDivisionError, match="division by zero"):
        divide(10,0)