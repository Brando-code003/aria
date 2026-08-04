"""Measures how often V2 (the trained classifier) predicts the right intent."""
from chatbot.chat_engine import IntentClassifierEngine
from chatbot.responses import RESPONSES
from chatbot.train_test_split import split_by_intent
from chatbot.training_data import TRAINING_DATA


def main() -> None:
    """Train on the practice pile, evaluate intent accuracy on the held-out quiz pile."""
    practice, quiz = split_by_intent(TRAINING_DATA, seed=42)

    phrases = [phrase for phrase, intent in practice]
    intents = [intent for phrase, intent in practice]

    engine = IntentClassifierEngine(replies=RESPONSES)
    engine.fit(phrases, intents)

    correct = 0
    for message, expected_intent in quiz:
        actual_intent = engine.predict_intent(message)
        if actual_intent == expected_intent:
            correct += 1
        else:
            print(f"FAILED: {message!r} -> {actual_intent!r} (expected {expected_intent!r})")

    print(f"\nAccuracy: {correct}/{len(quiz)}")


if __name__ == "__main__":
    main()
