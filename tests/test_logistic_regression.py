"""Unit tests for the logistic regression classifier."""
from chatbot.logistic_regression import LogisticRegression

""" Test the separate two clearly distinct classes"""
def test_fit_separates_two_clearly_distinct_classes() -> None:
    model = LogisticRegression(learning_rate=0.5, epochs = 2000)
    model.fit([[1, 0],[0, 1]] ,[1, 0])

    assert model.predict_proba([1, 0]) > 0.5
    assert model.predict_proba([0, 1]) < 0.5

""" Test the predict proba returns a probability where prediction is 0 < prediction < 1 """
def test_predict_proba_returns_a_probability() -> None:
    model = LogisticRegression(learning_rate=0.5, epochs = 2000)
    model.fit([[1, 0],[0, 1]] ,[1, 0])

    assert 0 < model.predict_proba([1, 0]) < 1
    assert 0 < model.predict_proba([0, 1]) < 1
    assert 0 < model.predict_proba([0, 0]) < 1
    assert 0 < model.predict_proba([1, 1]) < 1


def test_more_epochs_gives_more_confident_predictions() -> None:
    weak = LogisticRegression(learning_rate=0.5, epochs=1)
    weak.fit([[1, 0], [0, 1]], [1, 0])

    strong = LogisticRegression(learning_rate=0.5, epochs=2000)
    strong.fit([[1, 0], [0, 1]], [1, 0])

    assert strong.predict_proba([1, 0]) > weak.predict_proba([1, 0])

