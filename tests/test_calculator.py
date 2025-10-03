import pytest
from calculator import Calculator 

def test_add():
    c = Calculator()
    c.add(5)
    c.add(15)
    c.add(0)
    c.add(-25)
    assert c._memory == -5

def test_multiply():
    c = Calculator()
    c.multiply(5)
    assert c._memory == 0
    c.add(1)
    c.multiply(10)
    assert c._memory == 10
    c.multiply(5)
    assert c._memory == 50
    c.multiply(-2.5)
    assert c._memory ==-125

def test_divide():
    c = Calculator()
    c.divide(5)
    assert c._memory == 0
    c.add(100)
    c.divide(30)
    assert c._memory == 10/3