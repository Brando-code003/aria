# ARIA

**A**daptive **R**easoning & **I**ntelligent **A**ssistant

ARIA is a personal project to build a local AI assistant from the ground up, one capability at a time. The long-term goal is a multimodal assistant that can hold a conversation, see (computer vision), listen (voice recognition), and manage local tasks/workspace for productivity — with a reasoning layer tying it together.

This is also a learning project: each module is built in deliberately small, evaluated steps rather than reached for off-the-shelf. The reasoning behind each step is written down as it happens — see [Docs](#docs) below.

## Status

Only the **chatbot** module is under active development right now. Everything else is a placeholder for later.

| Module | Status |
|---|---|
| `chatbot/` | In progress — see below |
| `computer_vision/` | Not started |
| `vocal/` | Not started |
| `local_process/` | Not started |

### Chatbot progress

- **V1 — rule-based** (`chatbot/rule_based.py`): keyword matching against a hand-written `{keyword: reply}` dict, first match wins. Evaluated at 8/20 (40%) accuracy on a fixed test set — see `chatbot/evaluate/evaluate_v01.py`. Fails on phrasing that doesn't literally contain the keyword (e.g. "yo", "see you later").
- **V2 — trained classifier** (`chatbot/chat_engine.py`): a `BagOfWords` vectorizer (`chatbot/vectorizer.py`) feeds one `LogisticRegression` binary classifier per intent (`chatbot/logistic_regression.py`), trained by gradient descent on labelled examples (`chatbot/training_data.py`, 562 examples across 7 intents: `greeting`, `time`, `goodbye`, `open_application`, `open_website`, `search_file`, `system_information`), with varied replies per intent (`chatbot/responses.py`). A single held-out split scored 100/110 (≈91%); 5-fold stratified cross-validation (`chatbot/cross_validation.py`) gives a more honest **88.6% average (85.5%–93.0% range)** across 5 rotating splits — the single-split number turned out to sit near the optimistic end of that range, not a lucky fluke but not fully representative either. An even earlier version of this evaluation scored a fake 100%, from test phrases that overlapped almost entirely with training data — see [docs/learning-journal.md](docs/learning-journal.md).
- **TF-IDF experiment** (`chatbot/tfidf_vectorizer.py`): a swappable alternative to `BagOfWords`, weighting words by rarity instead of raw counts. A single split suggested a clear improvement (94.5% vs. 90.9%); 5-fold cross-validation reversed that — **87.4% average vs. BagOfWords' 88.6%**, no real difference. `BagOfWords` remains the default; `TfidfVectorizer` stays in the codebase as a measured, not-adopted alternative.

Full narrative of what was tried and why is in [docs/chatbot-evolution.md](docs/chatbot-evolution.md).

## Project structure

```
chatbot/            # V1 rule-based engine, V2 trained classifier, and evaluation scripts
  rule_based.py       # V1: keyword matching
  vectorizer.py        # V2: BagOfWords text-to-vector (punctuation-aware tokenizer)
  math_utils.py         # V2: sigmoid, binary cross-entropy
  logistic_regression.py # V2: LogisticRegression, trained by gradient descent
  training_data.py       # V2: labelled training phrases
  responses.py            # V2: varied reply phrasings per intent
  chat_engine.py           # V2: IntentClassifierEngine, wires it all together
  train_test_split.py      # V2: stratified 80/20 split for honest evaluation
  cross_validation.py       # V2: stratified 5-fold cross-validation
  tfidf_vectorizer.py        # V2: TF-IDF alternative to BagOfWords (measured, not adopted)
  evaluate/
computer_vision/     # placeholder
vocal/                # placeholder
local_process/        # placeholder
tests/                # pytest unit tests (23, covering rule_based, vectorizer, math_utils, logistic_regression, chat_engine)
docs/                 # decision log and learning journal
```

## How to run it

Rule-based chatbot (V1), interactive:

```
cd chatbot
python3 rule_based.py
```

Trained classifier (V2), interactive:

```
python3 -m chatbot.chat_engine
```

## How to evaluate it

```
python3 -m chatbot.evaluate.evaluate_v01
python3 -m chatbot.evaluate.evaluate_v02
python3 -m chatbot.cross_validation
```

## How to test it

```
pytest
```

## Tech stack

- Python 3.14
- `pytest` for tests
- `mypy` for type checking
- `ruff` for linting

## Docs

- [docs/chatbot-evolution.md](docs/chatbot-evolution.md) — what each chatbot version does, how to run/evaluate it, and results
- [docs/engineering-decisions.md](docs/engineering-decisions.md) — decision log: what was chosen and why
- [docs/learning-journal.md](docs/learning-journal.md) — running notes on what I learned along the way
