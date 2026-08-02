import math

def sigmoid(z: float) -> float:
    """ Squash the number between (0, 1)"""
    return 1 / (1 + math.exp(-z))