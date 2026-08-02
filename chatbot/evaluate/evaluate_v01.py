""" Measures How often the V.0.1 gives the right answer"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from rule_based import RuleBasedEngine



GREETING = "Hi! I'm your AI personal assistant."
TIME = "I can't tell time yet."
GOODBYE = "Goodbye."

TEST_CASES: list[tuple[str, str]] = [
    # Greetings
    ("hey there", GREETING),
    ("good morning", GREETING),
    ("yo", GREETING),
    ("hello, how are you?", GREETING),
    ("what's up?", GREETING),
    ("nice to see you", GREETING),
    ("hi there!", GREETING),

    # Time
    ("what time is it", TIME),
    ("got the time?", TIME),
    ("can you tell me the time?", TIME),
    ("what's the current time?", TIME),
    ("how late is it?", TIME),
    ("do you know what time it is right now?", TIME),
    ("give me the time please", TIME),

    # Goodbye
    ("see you later", GOODBYE),
    ("goodbye", GOODBYE),
    ("I have to go now", GOODBYE),
    ("catch you later", GOODBYE),
    ("talk to you soon", GOODBYE),
    ("alright, I'm heading out", GOODBYE),
]


def main() -> None:
    """Run every test case and report accuracy plus failures."""
    engine = RuleBasedEngine(
        rules={"hello": GREETING, "time": TIME, "bye": GOODBYE}
    )

    correct = 0
    for message, expected in TEST_CASES:
        actual = engine.respond(message)
        if actual == expected:
            correct += 1
        else:
            print(f"FAILED: {message!r} -> {actual!r}")

    print(f"\nAccuracy: {correct}/{len(TEST_CASES)}")


if __name__ == "__main__":
    main()