import random
from datetime import datetime

from chatbot.logistic_regression import LogisticRegression
from chatbot.responses import RESPONSES
from chatbot.tfidf_vectorizer import TfidfVectorizer
from chatbot.training_data import TRAINING_DATA
from chatbot.vectorizer import BagOfWords


class IntentClassifierEngine:
    """Chatbot engine that classifies intent, then looks up a reply.

    Implement the ChatEngine contract: respond(message) -> reply.
    """

    def __init__(self, replies: dict[str, list[str]], threshold: float = 0.5, vectorizer: BagOfWords | TfidfVectorizer | None = None) -> None:
        """Store the reply table and the minimum confidence to accept a prediction."""
        self._replies = replies
        self._threshold = threshold
        self._vectorizer = vectorizer if vectorizer is not None else BagOfWords()
        self._models: dict[str, LogisticRegression] = {}

    def fit(self, phrases: list[str], intents: list[str]) -> None:
          """Train one binary classifier per intent."""
          self._vectorizer.fit(phrases)
          vectors = [self._vectorizer.transform(p) for p in phrases]

          for intent in set(intents):
              labels = [1 if i == intent else 0 for i in intents]
              model = LogisticRegression(learning_rate=0.5, epochs=2000)
              model.fit(vectors, labels)
              self._models[intent] = model
    
    def predict_intent(self, message: str) -> str | None:
        """Return the predicted intent, or None if no intent clears the confidence threshold."""
        vector = self._vectorizer.transform(message)
        scores = {
            intent: model.predict_proba(vector)
            for intent, model in self._models.items()
        }
        best = max(scores, key=lambda intent: scores[intent])

        if scores[best] < self._threshold:
            return None
        return best

    def respond(self, message: str) -> str:
        """Return a reply for the given user message."""
        intent = self.predict_intent(message)
        if intent is None:
            return "I don't understand that yet."

        reply = random.choice(self._replies[intent])
        return reply.format(time=datetime.now().astimezone().strftime("%H:%M"))

if __name__ == "__main__":
    phrases = [phrase for phrase, intent in TRAINING_DATA]
    intents = [intent for phrase, intent in TRAINING_DATA]

    bow_engine = IntentClassifierEngine(replies=RESPONSES, vectorizer= BagOfWords())
    idf_engine = IntentClassifierEngine(replies=RESPONSES, vectorizer= TfidfVectorizer())
    bow_engine.fit(phrases, intents)
    idf_engine.fit(phrases, intents)
    while True:
        message = input("me:")
        if message == "quit":
            break
        print("aria:", idf_engine.respond(message))

            
