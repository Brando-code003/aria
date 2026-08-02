""" Unit tests for the bag-of-words vectorizer."""

from chatbot import vectorizer
from chatbot.vectorizer import BagOfWords


def test_transform_after_fit_returns_counts_over_learned_vocabulary() -> None:
    vectorizer = BagOfWords()
    vectorizer.fit(["cat dog", "dog bird"])

    vector = vectorizer.transform("dog dog cat")

    assert vector == [0 , 1 , 2]

def test_transform_ignores_words_outside_vocabulary() -> None:
    vectorizer = BagOfWords()
    vectorizer.fit(["cat dog"])

    vector = vectorizer.transform("cat fish")

    assert vector == [1, 0]

def test_transform_is_case_insensitive() -> None:
    vectorizer = BagOfWords()
    vectorizer.fit(["hello world"])

    vector = vectorizer.transform("HELLO WORLD")

    assert vector == [1, 1]

def test_transform_before_fit_returns_empty_vector() -> None:
    vectorizer = BagOfWords()

    vector = vectorizer.transform("anything")

    assert vector == []

