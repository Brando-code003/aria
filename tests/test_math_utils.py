import math
import pytest
from chatbot.math_utils import sigmoid , binary_cross_entropy


def test_sigmoid_input_equal_to_0() -> None:
    expected = sigmoid(0)
    assert expected == 0.5

def test_large_positive_input_approaches_one() -> None:
    assert sigmoid(10) == pytest.approx(0.9999546, abs=1e-6)


def test_large_negative_input_approaches_zero() -> None:
    assert sigmoid(-10) == pytest.approx(0.0000454, abs=1e-6)

# test where y_true = 1 and y_pred = 0
def test_binary_cross_entropy_1_0() -> None:
    assert binary_cross_entropy(1 , 0) == pytest.approx(34.538776394910684, abs=1e-14)

# test where y_true = 0 and y_pred = 1
def test_binary_cross_entropy_0_1() -> None:
    assert binary_cross_entropy(0 , 1) == pytest.approx(34.53957599234088, abs=1e-14)

def test_confident_correct_prediction_has_low_loss() -> None:
    assert binary_cross_entropy(1, 0.9) == pytest.approx(0.10536051565782628, abs=1e-9)

def test_wrong_prediction_costs_more_than_uncertainty() -> None:
    assert binary_cross_entropy(1.0, 0.3) > binary_cross_entropy(1.0, 0.5)




