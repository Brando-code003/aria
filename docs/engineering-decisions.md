# ENGINEERING DECISIONS

Short log of the choices made on this project and why, so I don't forget the reasoning later.

---

## 2026-07-31 — Start with a rule-based engine for V1

**Decision:** Build the first chatbot brain (`chatbot/rule_based.py`) as plain keyword matching: a dict of `{keyword: reply}`, first match wins.

**Why:** I wanted the simplest possible thing that could hold a conversation loop, before adding any ML. It's easy to reason about and easy to debug — no dependencies, no training step.

**Consequences:** Only caught 8/20 (40%) of my test phrases (see [chatbot-evolution.md](chatbot-evolution.md)) because it only matches literal substrings. This was expected and is what pushed me toward vector-based matching for V2.

---

## 2026-07-31 — Fix the evaluate script's import with a `sys.path` insert, not a package

**Decision:** `chatbot/evaluate/evaluate_v01.py` imports `RuleBasedEngine` from `chatbot/rule_based.py`, a parent directory. Plain `from rule_based import RuleBasedEngine` failed because Python only searches the script's own directory, not its parents. Fixed it by inserting the parent directory into `sys.path` at the top of the script instead of turning `chatbot/` into a proper package.

**Why:** It's a one-off evaluation script, not a library other code imports from. A `sys.path` hack is enough for now and doesn't require adding `__init__.py` files or changing how I run things.

**Consequences:** If `chatbot/` grows more cross-module imports, this should be revisited in favor of a real package (`__init__.py` + `python -m`), which plays nicer with tooling like mypy and pytest.

---

## 2026-07-31 — Move to vector representation (bag-of-words) for V2

**Decision:** Start `chatbot/vectorized.py` with a `BagOfWords` class that turns text into count vectors over a learned vocabulary, instead of adding more keywords/rules to V1.

**Why:** V1's failures were all cases of natural phrasing that don't contain the literal keyword ("hey there", "see you later", "yo"). Enumerating every phrasing by hand doesn't scale. Representing text numerically is the first step toward comparing messages by similarity instead of exact substrings.

**Consequences:** Not evaluated yet — no test suite or accuracy measurement for V2 like there is for V1.
