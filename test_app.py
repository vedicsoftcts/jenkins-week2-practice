import pytest
from app import add, divide, multi, sub

def test_add():
    assert add(2, 3) == 5
    assert add(-1, 1) == 0

def test_divide():
    assert divide(10, 2) == 5

def test_divide_by_zero():
    with pytest.raises(ValueError):
        divide(10, 0)
def test_multi():
    assert multi(3, 5) == 15
def test_sub():
    assert sub(12, 5) == 7
