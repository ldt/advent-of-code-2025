"""
tests for the day 1 challenge
"""

from day1 import Lx, Rx


def test_L_x():
    # 1 - start = 28, x = 4 => result should be 24
    assert Lx(28, 4) == 24
    # 2 - start = 19, x = 19 => result should be 0
    assert Lx(19, 19) == 0
    # 3 - start = 5, x = 19 => result should be 86
    assert Lx(5, 619) == 86


def test_R_x():
    # 1 - start = 28, x = 4 => result should be 24
    assert Rx(28, 4) == 32
    # 2 - start = 19, x = 19 => result should be 0
    assert Rx(99, 0) == 99
    # 3 - start = 5, x = 19 => result should be 86
    assert Rx(87, 919) == 6
