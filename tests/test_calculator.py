import pytest
from calculator import Calculator 

def test_memory_setter(): #we still can access c._memory = 4 but there is no way to ban that
    c = Calculator()
    with pytest.raises(AttributeError):
        c.memory = 4
    with pytest.raises(AttributeError):
        c.memory = 'abc'
    

def test_badtype():
    c = Calculator()
    with pytest.raises(TypeError):
         c.add('a')
    with pytest.raises(TypeError):
         c.multiply("123")
    with pytest.raises(TypeError):
         c.divide(c)
    with pytest.raises(TypeError):
         c.subtract((1,2))
    with pytest.raises(TypeError):
         c.sqrt([1,2,3,5])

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
    c.divide(-2)
    assert c.memory == -5/3

def test_divide_raiseError():
    c = Calculator()
    c.divide(5) #works because 0/5 == 0 so no problems
    with pytest.raises(ZeroDivisionError):
        c.divide(0) #0/0 is not working
    c.add(1)
    with pytest.raises(ZeroDivisionError):
        c.divide(0) #n/0 is not working


def test_reset():
    c = Calculator()
    c.add(15)
    assert c.memory == 15
    c.memory_reset()
    assert c.memory == 0
    c.add(-300)
    assert c.memory == -300
    c.memory_reset()
    assert c.memory == 0

def test_sqrt():
    c = Calculator()
    c.sqrt(0)
    assert c.memory == 0
    c.sqrt(9)
    assert c.memory == 3
    c.sqrt(4)
    assert c.memory == 5 #because we're adding square root of 4 to memory(which stores 3)
    c.memory_reset()
    c.sqrt(4)
    assert c.memory == 2

def test_sqrt_raiseError():
    c = Calculator()
    with pytest.raises(ValueError):
        c.sqrt(-10)
    with pytest.raises(ValueError):
        c.sqrt(-15)
    c.sqrt(15)


