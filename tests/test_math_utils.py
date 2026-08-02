import math
import pytest
from chatbot.math_utils import sigmoid


def test_sigmoid_input_equal_to_0() -> None:
    expected = 1 / (1 + math.exp(0))
    actual = sigmoid(0)
    assert expected == actual

def test_large_positive_input_approaches_one() -> None:
    assert sigmoid(10) == pytest.approx(0.9999546, abs=1e-6)


def test_large_negative_input_approaches_zero() -> None:
    assert sigmoid(-10) == pytest.approx(0.0000454, abs=1e-6)

