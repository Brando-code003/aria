"""Version 1 of the assistant brain: keyword matching against hand-written rules."""


class RuleBasedEngine:
    """Chatbot engine that answers by matching keywords against hand-written rules.

    This is Version 1 of the AI personal assistant brain. It implements the
    ChatEngine contract: respond(message) -> reply.
    """

    def __init__(self, rules: dict[str, str]) -> None:
        """Store the rules this engine will use.

        Args:
            rules: Maps a keyword pattern to the reply it triggers,
                e.g. {"hello": "Hi! I'm JARVIS."}
        """
        self._rules = rules

    def respond(self, message: str) -> str:
        """Return a reply for the given user message."""
        normalized = message.lower().strip()
        for pattern, reply in self._rules.items():
            if pattern in normalized:
                return reply
        return "I don't understand that yet."


if __name__ == "__main__":
    engine = RuleBasedEngine(
        rules={
            "hello": "Hi! I'm your AI personal assistant.",
            "time": "I can't tell time yet.",
            "bye": "Goodbye.",
        }
    )
    while True:
        message = input("Enter a message please: ")
        reply = engine.respond(message)
        print(reply)
        if "bye" in message.lower():
            break
