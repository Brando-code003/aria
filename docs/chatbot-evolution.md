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

Unlike V1, nothing here is hand-written per phrasing — the weights are learned from labelled examples (562 phrases across 7 intents in `training_data.py`: `greeting`, `time`, `goodbye`, `open_application`, `open_website`, `search_file`, `system_information`), so it can in principle generalize to wording it never saw during training, as long as the vocabulary overlaps with what it learned from.

The 4 new ones (`open_application`, `open_website`, `search_file`, `system_information`) recognize workspace-related requests — "open chrome," "search for my resume," "check my battery" — but only as intent *recognition*. Nothing here actually opens an app, searches a file, or reads system stats yet; that's deliberately separate, later work (Phase 3: tools), so language understanding doesn't get tangled up with operating-system logic.

Full derivation of the math (sigmoid, binary cross-entropy, the gradient descent update rule, a worked numeric example) is in [learning-journal.md](learning-journal.md).

### Files
- `chatbot/vectorizer.py` — `BagOfWords`: learns a vocabulary from training phrases, turns any sentence into a count vector over it. `_tokenize` strips punctuation off each word's edges (not the middle, so contractions like `"don't"` stay intact) so `"time?"` and `"time"` share one vocabulary slot instead of two.
- `chatbot/math_utils.py` — `sigmoid` and `binary_cross_entropy`, the two math primitives logistic regression is built from.
- `chatbot/logistic_regression.py` — `LogisticRegression`: a binary classifier trained by gradient descent (`fit`), predicting a probability (`predict_proba`).
- `chatbot/training_data.py` — `TRAINING_DATA`: 562 hand-labelled `(phrase, intent)` pairs across 7 intents (90 greeting, 97 time, 102 goodbye, 68 open_application, 84 open_website, 80 search_file, 41 system_information).
- `chatbot/responses.py` — `RESPONSES`: several varied reply phrasings per intent (instead of one fixed string), so replies don't repeat verbatim; the `time` entries use a `{time}` placeholder filled in with the real current time.
- `chatbot/chat_engine.py` — `IntentClassifierEngine`: wires the vectorizer and one `LogisticRegression` per intent together. `predict_intent(message)` returns the winning intent (or `None` below the confidence threshold); `respond(message)` calls that, then picks a random reply from `RESPONSES` and fills in `{time}`. Plus an interactive CLI loop.
- `chatbot/train_test_split.py` — `split()` and `split_by_intent()`: a stratified 80/20 split, seeded for reproducibility. `split_by_intent` divides each intent's examples separately (not the pooled 289) so every intent is represented in both the practice and quiz piles, and combines the three per-intent splits into one practice set and one quiz set.
- `chatbot/evaluate/evaluate_v02.py` — trains `IntentClassifierEngine` on the practice pile only (from `split_by_intent`), then checks `predict_intent` against the quiz pile — phrases the model never saw during training.
- `tests/test_logistic_regression.py` and `tests/test_chat_engine.py` — direct unit tests for `LogisticRegression` and `IntentClassifierEngine`, previously only exercised indirectly through the evaluate scripts. Use small, hand-picked, self-contained datasets (not `TRAINING_DATA`) so a bug in the real training data can't mask or be confused with a bug in the classifier itself.
- `chatbot/cross_validation.py` — `k_fold_split()` and `run_k_fold_cross_validation()`: stratified 5-fold cross-validation. Each intent's examples are shuffled once and divided into 5 chunks; each of the 5 rounds trains on 4 chunks and tests on the 5th, rotating which chunk is held out, so every example is tested exactly once across the 5 rounds — checks whether the single-split accuracy is representative or just a lucky/unlucky draw. `run_k_fold_cross_validation` takes a `vectorizer_factory` so it can run the identical procedure against any vectorizer.
- `chatbot/tfidf_vectorizer.py` — `TfidfVectorizer`: same `fit`/`transform` interface as `BagOfWords`, but weights each word's count by its idf (`log(total_documents / documents_containing_word)`), so rare, distinctive words count for more than common ones. Built as a separate, swappable alternative to `BagOfWords` (not a replacement) specifically so the two could be measured against each other — see Results below. `IntentClassifierEngine` now takes a `vectorizer` constructor argument (defaulting to `BagOfWords()`) to make that swap possible.

### How to run it?
```
python3 -m chatbot.chat_engine
```

### How to evaluate it?
```
python3 -m chatbot.evaluate.evaluate_v02
python3 -m chatbot.cross_validation
```

### Results
**100/110 (≈91%)** on a held-out set of phrases the model never trained on, across 7 intents.

First attempt (3 intents) scored 20/20 (100%), reusing the same 20 hand-typed phrases V1 was evaluated on. That number turned out to be meaningless: checking programmatically, 10 of those 20 phrases were byte-for-byte identical to phrases already in `TRAINING_DATA`, and the other 10 differed only by trailing punctuation or one extra word — effectively zero genuine overlap with unseen phrasing. A classifier trained to near-zero loss on its own test set will score close to 100% almost by construction; the number was measuring memorization, not generalization.

Fixed by building `chatbot/train_test_split.py`: before training, 20% of each intent's examples (chosen with a fixed seed, so the split is reproducible) are held out entirely and never shown to `fit()`. With the original 3 intents this gave **54/57 (≈95%)** — the first trustworthy accuracy V2 had.

Expanded from 3 intents to 7 (`open_application`, `open_website`, `search_file`, `system_information` added), 289 → 562 examples. Accuracy on the honest held-out split moved to **100/110 (≈91%)** — a reasonable dip given more classes to distinguish, with the same representation (bag-of-words) doing more work.

Two concrete data-quality bugs found and fixed while adding the new intents, both worth remembering: (1) the word `"messages"` had been used in an `open_website` training example (`"check my messages on facebook"`) *and* was the expected answer for an `open_application` example (`"open messages"`) — the model had genuinely learned that word as evidence for the wrong intent, not just ambiguity. Reworded the `open_website` example to remove the collision. (2) `open_application`'s training data used varied verbs (`launch`, `start`, `run`) while `open_website` leaned heavily on `"open"` — 34 of 84 `open_website` examples start with `"open"` vs. only 15 of 56 `open_application` examples. That imbalance made `"open"` alone a stronger learned signal for `open_website`, biasing ambiguous `"open X"` cases toward the wrong intent when `X` wasn't a recognized word. Added more `"open [app]"` examples to `open_application` to balance the ratio.

Also verified directly (not assumed) that the per-intent split is fully reproducible regardless of what else is in the dataset: running `split_by_intent` on `greeting`'s data alone vs. as part of the full 7-intent dataset produced byte-identical quiz sets. Confirmed that shifts in *which* held-out phrases fail between runs come from the model being retrained with more competing classes, not from the split itself changing.

**5-fold cross-validation** (`chatbot/cross_validation.py`) checked whether the single-split 100/110 was representative or just a lucky draw: **88.6% average, 85.5%–93.0% range** across 5 rotating splits (104/115, 106/114, 99/112, 95/111, 94/110 — the fold sizes sum to exactly 562, confirming every example was tested exactly once, no gaps or duplicates). The single-split number sat near the top of that range rather than the middle — not a fluke, but not fully representative either. 88.6% is the more honest number to trust going forward.

**TF-IDF vs. bag-of-words** (`chatbot/tfidf_vectorizer.py`): a single held-out split initially showed `TfidfVectorizer` clearly ahead — 104/110 (94.5%) vs. `BagOfWords`'s 100/110 (90.9%). Running the *same* 5-fold cross-validation on both reversed that conclusion:
```
BagOfWords:      88.6% average (85.5%-93.0% range)
TfidfVectorizer: 87.4% average (83.5%-91.2% range)
```
TF-IDF does not improve on plain bag-of-words on this dataset — the single-split "win" was a lucky draw, not a real effect. `BagOfWords` remains the default vectorizer; `TfidfVectorizer` stays in the codebase as a tested, fairly-measured alternative rather than being deleted or silently adopted.

### Lessons learned
Turning text into numbers (bag-of-words) unlocks training — a model can be *fit* to labelled examples instead of hand-written rule by rule. Getting a real accuracy number required two separate fixes: separating "what does the model think this message means" (`predict_intent`) from "what text should I actually say" (`respond`), since reply randomness makes exact-text comparison useless — and, more importantly, actually holding data out of training instead of testing on phrases the model had already memorized. A high accuracy number is only meaningful if the test data was genuinely unseen; "20/20" without checking for that turned out to be worth nothing.

Expanding intents also showed that hand-written training data can silently sabotage itself — reusing a word under the wrong label, or unevenly distributing verbs across intents, both look harmless while writing the data but directly bias what the model learns. Worth checking for this kind of collision explicitly, not just trusting that "more examples" always helps.

Also fixed `_tokenize`, which only lowercased and split on whitespace — punctuation stuck to a word stayed stuck (`"time?"` and `"time"` were different vocabulary entries). Fixed by stripping punctuation from each word's edges after splitting. Verified structurally, not just by re-running the evaluation: vocabulary size dropped and `"time?"` no longer appears in it at all, confirming the merge actually happened — even though it didn't flip any of the current held-out failures, since none of them happened to hinge on a punctuation collision. A fix can be correct and verified without moving the headline number; those are two different questions.

Added direct unit tests for `LogisticRegression` and `IntentClassifierEngine` (`tests/test_logistic_regression.py`, `tests/test_chat_engine.py`) — previously both were only exercised indirectly through the evaluate scripts, so a bug in the math or the wiring would only show up as a vague accuracy dip three layers away, with no way to tell which piece broke. Deliberately used tiny, hand-picked datasets instead of real `TRAINING_DATA`, so these tests check the mechanism in isolation and can't be broken by (or hide) a future data-quality bug like the `"messages"` collision above.

TF-IDF was the clearest demonstration yet of why single-split numbers can't be trusted: a single held-out split said TF-IDF was a clear improvement (+3.6 points), and full cross-validation on the identical data said it wasn't (-1.2 points, within noise). Not a hypothetical risk anymore — an actual conclusion flipped once measured properly. Comparing a new approach against a baseline is only meaningful if both are measured the same rigorous way; anything less risks shipping a change that doesn't actually help, on the strength of a lucky number.

