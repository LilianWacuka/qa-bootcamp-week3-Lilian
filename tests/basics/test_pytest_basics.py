# from weather_test import get_weather
# def test_get_weather():
#     assert get_weather(6) == "hot"
#     assert get_weather(15) == "cold"


from re import match

from sum_test import add, division
import pytest

def test_add():
    assert add(2, 3) == 5
    assert add(-1, 1) == 0
    assert add(0, 0) == 0

def test_division():
    assert division(10, 2) == 5
    assert division(9, 3) == 3
    with pytest.raises(ValueError, match="Cannot divide by zero"):
        division(10, 0)