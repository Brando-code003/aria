""" Convert text into numeric using bag-of-words-representation """
import string
class BagOfWords:
    """Maps text to count vectors over a fixed vocabulary."""

    def __init__(self) -> None:
        """Create an unfitted vectorizer with an empty vocabulary"""
        self._vocabulary: dict[str, int] = {}

    def fit(self, documents: list[str]) -> None:
        """Learn the vocabulary from a collection of training documents.

        documents: The training sentences to builf the vocabulary from.
        """
        unique_words: set[str] = set()
        for document in documents:
            unique_words.update(self._tokenize(document))
        self._vocabulary = {
            word: index for index, word in enumerate(sorted(unique_words))

        }
    
    def transform(self, document: str) -> list[int]:
        """Convert one document into a count vector over the learned vocabulary.
        
        Words absent from the vocabulary ignored
        """
        vector = [0] * len(self._vocabulary)
        for word in self._tokenize(document):
            index = self._vocabulary.get(word)
            if index is not None:
                vector[index] += 1
        return vector
    
    @staticmethod
    def _tokenize(text: str) -> list[str]:
        """Split raw text into lowercase words"""
        words = text.lower().strip().split()
        return [word.strip(string.punctuation) for word in words]

