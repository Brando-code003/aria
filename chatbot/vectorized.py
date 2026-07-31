""" Convert text into numeric using bag-of-words-representation"""

class BagOfWords:
    """Maps text to count vectors over a fixed vocabulary."""

    def __init__(self) -> None:
        """Create an unfitted vectorizer with an empty vocabulary"""
        self._vocabulary: dict[str, int] = {}

    def fit(self, documents: list[str]) -> None:
        """Learn the vocabulary from a collection of training documents.

        documents: The training sentences to builf the vocabulary from.
        """
