"""Unit tests for the rule-based chat engine."""

from chatbot.rule_based import RuleBasedEngine


def test_matching_keyword_returns_its_reply() -> None:
    engine = RuleBasedEngine(rules={"hello": "Hi!"})

    reply = engine.respond("Hello there!")

    assert reply == "Hi!"


def test_unmatched_message_returns_fallback() -> None:
    engine = RuleBasedEngine(rules={"hello": "Hi!"})

    reply = engine.respond("What is the weather")

    assert reply == "I don't understand that yet."


def test_uppercase_message_still_matches_lowercase_rule() -> None:
    engine = RuleBasedEngine(rules={"hello": "Hi!"})

    reply = engine.respond("HELLO THERE")

    assert reply == "Hi!"


def test_surrounding_whitespace_is_ignored() -> None:
    engine = RuleBasedEngine(rules={"hello": "Hi!"})

    reply = engine.respond("   hello   ")

    assert reply == "Hi!"


def test_first_matching_rule_wins() -> None:
    engine = RuleBasedEngine(rules={"hell": "Second", "hello": "First"})

    reply = engine.respond("hello")

    assert reply == "Second"