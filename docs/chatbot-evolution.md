# CHAT BOT EVOLUTION

## V1 version 

### Description
The V1 version was a simple prototype to learn the basics in `chatbot/rule_based.py`. It's a `RuleBasedEngine` that matches keywords against a small set of hand-written rules (`hello`, `time`, `bye`) and returns a fixed reply when a keyword is found anywhere in the message. If no keyword matches, it falls back to `"I don't understand that yet."`.

The program gives a prompt when you enter text. The output was too narrow because it only reacts to the exact keyword it was given, not the many ways people actually phrase a greeting, a time question, or a goodbye. Writing a deterministic rule for every possible phrasing isn't realistic.

### Files
- `chatbot/rule_based.py` — the `RuleBasedEngine` and an interactive CLI loop.
- `chatbot/evaluate/evaluate_v01.py` — a fixed set of 20 test phrases (7 greetings, 7 time questions, 6 goodbyes) run against the engine to measure accuracy.

### How to run it?
```
cd chatbot
python3 rule_based.py
```

### How to evaluate it?
```
cd chatbot
python3 -m evaluate.evaluate_v01
```

### Results
8/20 correct (40% accuracy). The `time` rule scores well since every test phrase contains the word "time". Most `hello` and `bye` phrasings fail because they don't literally contain the keyword — e.g. "hey there", "yo", "see you later", "catch you later" don't contain "hello" or "bye".

### Lessons learned
Single-keyword matching doesn't generalize to natural phrasing. To recognize intent from varied wording, the next version needs something beyond exact substring matching — this is what motivated V2 (`chatbot/vectorized.py`), which starts representing text as vectors (bag-of-words) instead of matching literal keywords.


