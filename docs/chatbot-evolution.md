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
python3 -m chatbot.evaluate.evaluate_v01
```

### Results
8/20 correct (40% accuracy). The `time` rule scores well since every test phrase contains the word "time". Most `hello` and `bye` phrasings fail because they don't literally contain the keyword — e.g. "hey there", "yo", "see you later", "catch you later" don't contain "hello" or "bye".

### Lessons learned
Single-keyword matching doesn't generalize to natural phrasing. To recognize intent from varied wording, the next version needs something beyond exact substring matching — this is what motivated V2 (`chatbot/vectorizer.py`), which starts representing text as vectors (bag-of-words) instead of matching literal keywords.

## V2 version

### Description
V2 replaces substring matching with a trained numeric classifier: `IntentClassifierEngine` in `chatbot/chat_engine.py`. A message is converted into a word-count vector by `BagOfWords` (`chatbot/vectorizer.py`), then scored by one `LogisticRegression` binary classifier per intent (`chatbot/logistic_regression.py`), trained by gradient descent on `chatbot/training_data.py`. The intent with the highest predicted probability wins, unless every score is below a confidence threshold (`0.5` by default), in which case it falls back to the same `"I don't understand that yet."` as V1.

Unlike V1, nothing here is hand-written per phrasing — the weights are learned from labelled examples (289 phrases across `greeting`, `time`, `goodbye` in `training_data.py`), so it can in principle generalize to wording it never saw during training, as long as the vocabulary overlaps with what it learned from.

Full derivation of the math (sigmoid, binary cross-entropy, the gradient descent update rule, a worked numeric example) is in [learning-journal.md](learning-journal.md).

### Files
- `chatbot/vectorizer.py` — `BagOfWords`: learns a vocabulary from training phrases, turns any sentence into a count vector over it.
- `chatbot/math_utils.py` — `sigmoid` and `binary_cross_entropy`, the two math primitives logistic regression is built from.
- `chatbot/logistic_regression.py` — `LogisticRegression`: a binary classifier trained by gradient descent (`fit`), predicting a probability (`predict_proba`).
- `chatbot/training_data.py` — `TRAINING_DATA`: 289 hand-labelled `(phrase, intent)` pairs across the three intents (90 greeting, 97 time, 102 goodbye).
- `chatbot/responses.py` — `RESPONSES`: several varied reply phrasings per intent (instead of one fixed string), so replies don't repeat verbatim; the `time` entries use a `{time}` placeholder filled in with the real current time.
- `chatbot/chat_engine.py` — `IntentClassifierEngine`: wires the vectorizer and one `LogisticRegression` per intent together. `predict_intent(message)` returns the winning intent (or `None` below the confidence threshold); `respond(message)` calls that, then picks a random reply from `RESPONSES` and fills in `{time}`. Plus an interactive CLI loop.
- `chatbot/train_test_split.py` — `split()` and `split_by_intent()`: a stratified 80/20 split, seeded for reproducibility. `split_by_intent` divides each intent's examples separately (not the pooled 289) so every intent is represented in both the practice and quiz piles, and combines the three per-intent splits into one practice set and one quiz set.
- `chatbot/evaluate/evaluate_v02.py` — trains `IntentClassifierEngine` on the practice pile only (from `split_by_intent`), then checks `predict_intent` against the quiz pile — phrases the model never saw during training.

### How to run it?
```
python3 -m chatbot.chat_engine
```

### How to evaluate it?
```
python3 -m chatbot.evaluate.evaluate_v02
```

### Results
**54/57 (≈95%)** on a held-out set of phrases the model never trained on.

First attempt scored 20/20 (100%), reusing the same 20 hand-typed phrases V1 was evaluated on. That number turned out to be meaningless: checking programmatically, 10 of those 20 phrases were byte-for-byte identical to phrases already in `TRAINING_DATA`, and the other 10 differed only by trailing punctuation or one extra word — effectively zero genuine overlap with unseen phrasing. A classifier trained to near-zero loss on its own test set will score close to 100% almost by construction; the number was measuring memorization, not generalization.

Fixed by building `chatbot/train_test_split.py`: before training, 20% of each intent's examples (chosen with a fixed seed, so the split is reproducible) are held out entirely and never shown to `fit()`. `evaluate_v02.py` now trains only on the 232-example practice pile and checks `predict_intent` against the 57-example quiz pile — verified to have zero overlap with the practice pile. The real number, 54/57, is lower than the fake 100% but is the first trustworthy accuracy V2 has had.

Three concrete failures on the held-out set: `"I need to leave"` and `"how have you been"` both scored below the confidence threshold and returned `None`; `"evening"` was misclassified as `goodbye` instead of `greeting`.

### Lessons learned
Turning text into numbers (bag-of-words) unlocks training — a model can be *fit* to labelled examples instead of hand-written rule by rule. Getting a real accuracy number required two separate fixes: separating "what does the model think this message means" (`predict_intent`) from "what text should I actually say" (`respond`), since reply randomness makes exact-text comparison useless — and, more importantly, actually holding data out of training instead of testing on phrases the model had already memorized. A high accuracy number is only meaningful if the test data was genuinely unseen; "20/20" without checking for that turned out to be worth nothing.

