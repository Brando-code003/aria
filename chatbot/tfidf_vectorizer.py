import math
import string


class TfidfVectorizer:
    """Maps text to TF-IDF weighted vectors over a fixed vocabulary."""

    def __init__(self) -> None:

        self._vocabulary: dict[str, int] = {}
        self._idf: dict[str, float] ={}

    def fit(self, documents:list[str]) -> None:

        # Step 1: build the vocabulary — you already know this part,
        # it's identical to BagOfWords.fit()

        unique_words: set[str] = set()
        for document in documents:
            unique_words.update(self._tokenize(document))
        self._vocabulary = {
            word : index for index, word in enumerate(sorted(unique_words))
        }

         # Step 2: for each vocabulary word, count how many documents
         # contain it at least once (not total occurrences!)
        document_frequency: dict[str, int] = {word: 0 for word in self._vocabulary}
        for document in documents:
           words_in_this_document = set(self._tokenize(document))
           for word in words_in_this_document:
             if word in document_frequency:
              document_frequency[word] += 1

        # Step 3: turn document_frequency into self._idf, using:
        #   idf(word) = log(total_documents / document_frequency[word])

        
        self._idf = { 
            word: math.log(len(documents) / document_frequency[word]) for word in document_frequency
        }
        
    def transform(self, document: str) -> list[float]:
        vector = [0.0] * len(self._vocabulary)
        for word in self._tokenize(document):
            index = self._vocabulary.get(word)
            if index is not None:
                vector[index] += self._idf[word]
        return vector


        



    @staticmethod
    def _tokenize(text: str) -> list[str]:
        words = text.lower().strip().split()
        return [word.strip(string.punctuation) for word in words]
