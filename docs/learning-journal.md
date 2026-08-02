# LEARNING JOURNAL

Notes to myself on what I learned while building this project.

---

## 2026-07-31 — Rule-based chatbot and why it's not enough

Built `RuleBasedEngine`: a dict of keywords to replies, first substring match wins. Fast to write, easy to understand.

Wrote `evaluate_v01.py` to actually measure it instead of eyeballing a few manual tests — 20 phrases, three intents (greeting, time, goodbye). Got 40% (8/20). The `time` rule looked "solved" only because every test phrase happened to contain the word "time" — that's a hole in my test set as much as a strength of the rule. Greetings and goodbyes failed almost every time they didn't literally contain "hello" or "bye" (e.g. "yo", "catch you later").

**Takeaway:** exact keyword matching can't generalize to how people actually talk. Measuring accuracy with a fixed test set (instead of just trying a few phrases by hand) is what made this obvious — it wouldn't have been as clear just chatting with it interactively.

## 2026-07-31 — Python's import model bit me

Split the evaluator into its own `chatbot/evaluate/` folder and the import broke: `from rule_based import RuleBasedEngine` couldn't find the module.

**Takeaway:** a plain `import`/`from X import Y` only looks in the running script's own directory and installed packages — never in parent directories, even if the file is right there. Two ways to fix it: (1) push the parent directory onto `sys.path` manually, or (2) make the whole thing a real package (`__init__.py` everywhere) and run it with `python -m package.module` so Python resolves it from the project root. Went with (1) for now since it's just one script — see [engineering-decisions.md](engineering-decisions.md).

## 2026-07-31 — Starting to think in vectors

Started `BagOfWords` in `vectorized.py`: `fit()` learns a vocabulary from training documents, `transform()` turns a sentence into a count vector over that vocabulary. This is the first step away from "does the string contain X" and toward representing meaning numerically, which is what V2 needs to do better than V1's 40%.

Haven't wired it into an actual chatbot engine yet or evaluated it — next step.
