import math

EPSILON = 1e-15
def sigmoid(z: float) -> float:
    """ Squash the number between (0, 1)"""
    return 1 / (1 + math.exp(-z))

def binary_cross_entropy(y_true: float, y_pred: float) -> float:
    """Measure how wrong a single probability prediction is.

    Args:
        y_true: The correct label, either 0.0 or 1.0.
        y_pred: The model's predicted probability, between 0 and 1.
    """
    y_pred = min(max(y_pred, EPSILON), 1.0 - EPSILON)
    L = - (y_true * math.log(y_pred) + (1 - y_true) * math.log(1 - y_pred))
    return L

if __name__ == "__main__":
    print(binary_cross_entropy(1, 0.5))