import helloworld
import pytest

def test_sumar():
    assert helloworld.sumar(1, 2) == 3

def test_restar():
    assert helloworld.restar(1, 2) == -1