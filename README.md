# MARLO

**M**ultimodal **A**I **R**easoning & **L**earning **O**rchestrator

Marlo is a personal project to build a local AI assistant from the ground up, one capability at a time. The long-term goal is a multimodal assistant that can hold a conversation, see (computer vision), listen (voice recognition), and manage local tasks/workspace for productivity — with a reasoning layer tying it together.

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
- **V2 — vectorized (in progress)** (`chatbot/vectorizer.py`): a `BagOfWords` class that turns text into count vectors over a learned vocabulary. Not yet wired into a chat engine or evaluated.

Full narrative of what was tried and why is in [docs/chatbot-evolution.md](docs/chatbot-evolution.md).

## Project structure

```
chatbot/            # V1 rule-based engine, V2 vectorizer, and evaluation scripts
  rule_based.py
  vectorizer.py
  evaluate/
computer_vision/     # placeholder
vocal/                # placeholder
local_process/        # placeholder
tests/                # pytest unit tests
docs/                 # decision log and learning journal
```

## How to run it

Rule-based chatbot (V1), interactive:

```
cd chatbot
python3 rule_based.py
```

## How to evaluate it

```
cd chatbot
python3 -m evaluate.evaluate_v01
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
