"""Logistic regression classifier trained by gradient descent."""

from chatbot.math_utils import binary_cross_entropy, sigmoid


class LogisticRegression:
    """Binary classifier: predicts the probability that a vector belongs to class 1."""

    def __init__(self, learning_rate: float = 0.1, epochs: int = 100) -> None:
        """Configure training hyperparameters."""
        self._learning_rate = learning_rate
        self._epochs = epochs
        self._weights: list[float] = []
        self._bias = 0.0

    def _compute_z(self, x: list[float]) -> float:
        """Return the weighted sum of features plus bias."""
        total = self._bias
        for i in range(len(x)):
            total += self._weights[i] * x[i]
        return total

    def predict_proba(self, x: list[float]) -> float:
        """Return the predicted probability that x belongs to class 1."""
        return sigmoid(self._compute_z(x))

    def fit(self, vectors: list[list[float]], labels: list[int]) -> None:
        """Learn weights from labelled training vectors.

        Args:
            vectors: One feature vector per training example.
            labels: The correct class (0 or 1) for each vector.
        """
        self._weights = [0.0] * len(vectors[0])
        self._bias = 0.0

        for epoch in range(self._epochs):
            total_loss = 0.0
            for x, y in zip(vectors, labels):
                y_pred = self.predict_proba(x)
                total_loss += binary_cross_entropy(y, y_pred)

                gradient = y_pred - y
                for i in range(len(x)):
                    self._weights[i] -= self._learning_rate * gradient * x[i]
                self._bias -= self._learning_rate * gradient

            if epoch % 1000 == 0:
                print(f"epoch {epoch:3d}  loss {total_loss / len(vectors):.4f}")


if __name__ == "__main__":
    model = LogisticRegression(learning_rate=0.0001, epochs=1000000)
    model.fit([[1, 0], [0, 1]], [1, 0])
    print(model.predict_proba([1, 0]))    # should be high
    print(model.predict_proba([0, 1]))    # should be low
