"""K-fold cross-validation: check whether the held-out accuracy is stable, not a lucky split."""
import random
from collections.abc import Callable

from chatbot.chat_engine import IntentClassifierEngine
from chatbot.responses import RESPONSES
from chatbot.tfidf_vectorizer import TfidfVectorizer
from chatbot.training_data import TRAINING_DATA
from chatbot.vectorizer import BagOfWords


def k_fold_split(examples: list[tuple[str, str]], k: int, seed: int) -> list[tuple[list, list]]:
    """Split examples into k stratified folds, returning k (train, test) pairs.

    Each intent's examples are shuffled once and divided into k roughly-equal
    chunks, so every fold contains a proportional slice of every intent, and
    every example ends up in the test slice of exactly one fold.
    """
    intents = {intent for phrase, intent in examples}

    chunks_by_intent: dict[str, list[list[tuple[str, str]]]] = {}
    for intent in intents:
        this_intents_examples = [pair for pair in examples if pair[1] == intent]
        random.seed(seed)
        shuffled = this_intents_examples.copy()
        random.shuffle(shuffled)
        chunks_by_intent[intent] = [shuffled[i::k] for i in range(k)]

    folds = []
    for fold_index in range(k):
        test: list[tuple[str, str]] = []
        train: list[tuple[str, str]] = []
        for intent in intents:
            test += chunks_by_intent[intent][fold_index]
            for chunk_index in range(k):
                if chunk_index != fold_index:
                    train += chunks_by_intent[intent][chunk_index]
        folds.append((train, test))
    return folds


def run_k_fold_cross_validation(
    examples: list[tuple[str, str]],
    k: int,
    seed: int,
    vectorizer_factory: Callable[[], BagOfWords | TfidfVectorizer] = BagOfWords,
) -> list[float]:
    """Train and evaluate k times, once per fold, and report accuracy for each.

    vectorizer_factory is called once per fold to build a fresh, untrained
    vectorizer (BagOfWords or TfidfVectorizer), so each fold starts clean.
    """
    folds = k_fold_split(examples, k, seed)
    accuracies = []

    for round_number, (train, test) in enumerate(folds, start=1):
        phrases = [phrase for phrase, intent in train]
        intents = [intent for phrase, intent in train]

        engine = IntentClassifierEngine(replies=RESPONSES, vectorizer=vectorizer_factory())
        engine.fit(phrases, intents)

        correct = sum(
            1 for message, expected in test if engine.predict_intent(message) == expected
        )
        accuracy = correct / len(test)
        accuracies.append(accuracy)
        print(f"fold {round_number}: {correct}/{len(test)} ({accuracy:.1%})")

    average = sum(accuracies) / len(accuracies)
    print(f"\naverage accuracy across {k} folds: {average:.1%}")
    print(f"range: {min(accuracies):.1%} - {max(accuracies):.1%}")
    return accuracies


if __name__ == "__main__":
    print("=== BagOfWords ===")
    run_k_fold_cross_validation(TRAINING_DATA, k=5, seed=42, vectorizer_factory=BagOfWords)

    print("\n=== TfidfVectorizer ===")
    run_k_fold_cross_validation(TRAINING_DATA, k=5, seed=42, vectorizer_factory=TfidfVectorizer)
