"""Unit tests for the IntentClassifierEngine."""
from chatbot.chat_engine import IntentClassifierEngine

PHRASES = ["hello", "hi", "hey", "bye", "goodbye", "see you"]
INTENTS = ["greeting", "greeting", "greeting", "goodbye", "goodbye", "goodbye"]
REPLIES = {"greeting": ["Hi!"], "goodbye": ["Bye!"]}


def test_predict_intent_returns_the_correct_intent() -> None:
    engine = IntentClassifierEngine(replies=REPLIES)
    engine.fit(PHRASES, INTENTS)

    assert engine.predict_intent("hello") == "greeting"
    assert engine.predict_intent("bye") == "goodbye"


def test_predict_intent_returns_none_below_threshold() -> None:
    engine = IntentClassifierEngine(replies=REPLIES, threshold=0.999999)
    engine.fit(PHRASES, INTENTS)

    assert engine.predict_intent("hello") is None


def test_respond_returns_a_reply_from_the_replies_dict() -> None:
    engine = IntentClassifierEngine(replies=REPLIES)
    engine.fit(PHRASES, INTENTS)

    assert engine.respond("hello") in REPLIES["greeting"]


def test_respond_returns_fallback_when_below_threshold() -> None:
    engine = IntentClassifierEngine(replies=REPLIES, threshold=0.999999)
    engine.fit(PHRASES, INTENTS)

    assert engine.respond("hello") == "I don't understand that yet."
