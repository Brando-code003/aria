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

## 2026-08-03 — V2 becomes a real trained classifier, and how it differs from V1

V1 and V2 solve the same problem — "figure out what the user means" — with two fundamentally different mechanisms. Writing down the contrast while it's fresh, plus every formula V2 depends on.

### V1: deterministic rule matching

`RuleBasedEngine` has no numbers, no training step, no notion of "close enough." Given a message, it lowercases it and checks whether each hand-written keyword is a literal substring. First match wins; no match falls back to a fixed string. There is nothing to learn — the rules are hardcoded once, by me, and never change based on data. Its ceiling is exactly the set of phrasings I thought to enumerate, which is why it capped out at 8/20 (40%) — most greetings and goodbyes in the test set simply don't contain the literal word "hello" or "bye".

### V2: a numeric, trained classifier

V2 (`chatbot/vectorizer.py`, `chatbot/math_utils.py`, `chatbot/logistic_regression.py`, `chatbot/chat_engine.py`) replaces substring matching with three cooperating pieces:

1. **`BagOfWords`** turns text into numbers. `fit()` learns a fixed vocabulary (every unique word across the training phrases, alphabetically indexed); `transform()` turns any sentence into a vector of word counts over that vocabulary. This is what makes the rest of the pipeline possible — you can't do arithmetic on the string `"hey there"`, but you can do arithmetic on `[0, 1, 0, 1, ...]`.
2. **`LogisticRegression`** is trained per intent (one binary classifier for `greeting`, one for `time`, one for `goodbye` — see `training_data.py`), rather than one fixed rule set. Instead of me writing the rule, gradient descent *finds* the weights from labelled examples.
3. **`IntentClassifierEngine`** ties them together: vectorize the message, ask every per-intent model for a probability, take the intent with the highest score, and only answer if that score clears a confidence threshold (`0.5` by default) — otherwise fall back to `"I don't understand that yet."`, same fallback spirit as V1.

The core difference: **V1's behavior is fixed at write-time by me; V2's behavior is fixed at train-time by data.** V2 can in principle generalize to phrasings it never saw, because it's reasoning over shared vocabulary and learned weights rather than exact substrings — though it inherits its own new limitation: bag-of-words throws away word order, so it can still be fooled by two sentences using the same words in a very different sense.

### The formulas

**Sigmoid** — squashes any real number into a probability between 0 and 1:
```
sigmoid(z) = 1 / (1 + e^-z)
```

**Weighted sum (`z`)** — the linear combination of feature counts and learned weights, plus a bias term:
```
z = (w[0]*x[0] + w[1]*x[1] + ... + w[n]*x[n]) + bias
```
This is `compute_z` in `logistic_regression.py`, and it's what gets passed into `sigmoid` to produce a prediction:
```
y_pred = sigmoid(z)
```

**Binary cross-entropy** — how wrong one prediction was, given the true label (`y_true` is `0` or `1`, `y_pred` is the predicted probability):
```
loss = -(y_true * log(y_pred) + (1 - y_true) * log(1 - y_pred))
```
This is the number `fit()` is implicitly trying to minimize over every training example, every epoch (see `total_loss` in `LogisticRegression.fit`).

**Gradient descent update rule** — how weights and bias move after each training example, using `error = y_pred - y_true` as the direction and size of the mistake:
```
error = y_pred - y_true

w[i] = w[i] - learning_rate * error * x[i]     (per feature i)
bias = bias - learning_rate * error
```
Worked through with actual numbers, for one training example (`x = [1, 0]`, `w = [0.2, -0.1]`, `bias = 0.05`, `y_true = 1`, `learning_rate = 0.1`):
```
z      = 0.2*1 + (-0.1)*0 + 0.05        = 0.25
y_pred = sigmoid(0.25)                  ≈ 0.5622
error  = 0.5622 - 1                     = -0.4378

w[0]   = 0.2   - 0.1 * (-0.4378) * 1    ≈ 0.24378
w[1]   = -0.1  - 0.1 * (-0.4378) * 0    = -0.1        (unchanged: x[1] was 0)
bias   = 0.05  - 0.1 * (-0.4378)        ≈ 0.09378
```
The model predicted `0.56` for something that should have been `1`, so `error` is negative, which pushes every weight *up* — but only for features actually present in the message (`x[i] != 0`). `w[1]` doesn't move at all, because that word wasn't in this particular training example: no evidence, no update.

**Takeaway:** V1 is "does the string contain X". V2 is "how much does the presence of each known word push the probability of each intent up or down, learned from examples rather than guessed by hand." Not yet evaluated with a fixed test set the way V1 was (see `evaluate_v01.py`) — that's the natural next step, so V2's actual accuracy is still an open question rather than a measured one.

## 2026-08-04 — V2's "100%" was fake, and what a real held-out test looks like

Built `evaluate_v02.py` reusing the same 20 phrases from `evaluate_v01.py`, just relabelled with expected intent instead of expected reply text. Got 20/20 (100%). Should have been suspicious immediately — nothing is ever *that* clean.

Checked it properly instead of trusting the number: of those 20 "test" phrases, 10 were exact string matches already sitting in `TRAINING_DATA` (`"hey there"`, `"good morning"`, `"yo"`, `"nice to see you"`, `"what time is it"`, and five more), and the other 10 differed from a training phrase only by punctuation or one extra word. Zero of the 20 were genuinely novel. The classifier wasn't generalizing — it was being quizzed on sentences it had already memorized during training. 100% accuracy on your own training data is close to guaranteed for a model trained to near-zero loss; it says nothing about how it handles anything new.

**Takeaway:** an accuracy number is only meaningful if the test data was never seen during training. It's easy to accidentally violate this — I didn't deliberately reuse training phrases, I just wrote a "test set" without checking it against training data first, and the overlap crept in unnoticed.

**The fix — an actual train/test split:** built `chatbot/train_test_split.py`. `split()` takes one list of `(phrase, intent)` pairs and a seed, and randomly holds out 20% of it (`random.sample`, seeded for reproducibility) as a "quiz pile," returning the rest as a "practice pile." `split_by_intent()` calls `split()` separately for each of the three intents (not on the pooled 289 examples at once) and combines the results — this is a **stratified split**: doing it per-intent guarantees every intent shows up in both piles, instead of risking an unlucky pooled-random draw that skips an intent entirely. Verified programmatically: 232 practice + 57 quiz = 289 (nothing lost), zero overlap between the two piles.

Re-ran evaluation training only on the practice pile, testing only on the quiz pile: **54/57 (≈95%)**. Lower than the fake 100%, but real — three genuine failures to learn from (`"I need to leave"` and `"how have you been"` scored below the confidence threshold and returned `None`; `"evening"` was misclassified as `goodbye`).

**Also learned along the way:** `random.sample(population, k)` needs an explicit count `k` — it doesn't give you a count back, it gives you the picked items directly, so "how many to pick" has to be computed separately (`len(examples) * 20 // 100`, using integer division so `random.sample` gets an `int`, not a `float`). And `k`-fold cross-validation (repeating the whole split-train-evaluate cycle multiple times and averaging the scores) is a stronger check than a single split, since one split can still be lucky or unlucky — worth doing later, not needed to get today's honest baseline.

## 2026-08-04 — Expanding to 7 intents, and two ways training data can quietly sabotage itself

With an honest evaluation baseline in place (54/57), it was finally safe to add more intents without wondering whether a rising accuracy number meant anything. Added `open_application`, `open_website`, `search_file`, `system_information` — 289 → 562 examples. Accuracy on the held-out split: **100/110 (≈91%)**, down from 95% with 3 intents, which is expected — more classes to tell apart, same simple bag-of-words representation.

Two failures were worth digging into properly instead of shrugging off as "bag-of-words is limited":

**`"open finder"` and `"open messages"` (both `open_application`) were misclassified as `open_website`.** Checked concretely rather than guessing why:
- `"finder"` never appears in *any* practice-pile phrase, across all 7 intents — it's not even in the vocabulary. The model has zero information about that word; it wasn't "confused," it just never saw it.
- `"messages"` *does* appear in the practice pile — but I'd written `"I need to check my messages on facebook"` as an `open_website` example, while `"open messages"` was an `open_application` example. The model had genuinely learned "`messages` → `open_website`" from my own data. Not ambiguity — an actual labelling collision I introduced.
- Separately, `open_website`'s training data leaned on the word `"open"` far more than `open_application`'s did (34/84 vs. 15/56 examples starting with `"open"`), because I gave `open_application` more verb variety (`launch`, `start`, `run`, `fire up`) but kept reaching for `"open"` for websites. That imbalance alone biases any ambiguous `"open X"` case toward `open_website`.

**Takeaway:** a classifier can be "wrong" for reasons that have nothing to do with its architecture — sloppy training data (a word reused under the wrong label, or verbs distributed unevenly across intents) will actively teach it the wrong thing, and it'll look like a model limitation unless you actually check the data. Fixed by rewording the colliding example and adding more `"open [app]"` phrasings to `open_application` to balance the ratio — `"open finder"` resolved outright; `"open messages"` improved from confidently wrong to uncertain (`None`), which is real progress even though not yet fully correct.

**Also verified, not assumed:** whether the train/test split itself was still trustworthy as the dataset grew. Ran `split_by_intent` on `greeting`'s 90 examples alone, then again as part of the full 562-example dataset — identical 18-item quiz set both times, byte for byte. The split is fully reproducible regardless of what else is in the data, confirming the earlier design (reseeding fresh inside every `split()` call) works as intended. What *did* change between runs was which held-out phrases the model got right — because the model itself is retrained from scratch every time an intent is added, so more competing classes shift its decision boundaries even for phrases it's always been tested on. Worth knowing the difference: a changed failure list isn't automatically a bug in the evaluation.

## 2026-08-04 — Tokenizer punctuation fix, and testing the classifier in isolation

Two smaller milestones after the intent expansion.

**Tokenizer fix:** `_tokenize` only did `.lower().strip().split()` — punctuation glued to a word stayed glued (`"time?"` was a different vocabulary entry than `"time"`). Fixed by stripping punctuation off each word's *edges* after splitting (`word.strip(string.punctuation)`), which leaves contractions like `"don't"` untouched since the apostrophe sits in the middle, not an edge. Verified the fix actually did something structurally — vocabulary size dropped, and `"time?"` is no longer in it at all — even though re-running the evaluation gave the identical 100/110, since none of the current held-out failures happened to hinge on a punctuation collision. Worth remembering: a fix can be real and verified without moving the headline metric; those are separate questions, and checking the underlying mechanism (not just re-running the top-level number) is what actually confirms the fix worked.

**Unit tests for `LogisticRegression` and `IntentClassifierEngine`:** both had only ever been exercised indirectly, through the evaluate scripts — meaning a bug in the gradient descent math or the intent-wiring logic would only ever show up as a vague accuracy dip, three layers removed from the actual broken code. Wrote `tests/test_logistic_regression.py` (3 tests: `fit` separates two distinct classes correctly; `predict_proba` always returns a valid probability, even for inputs never seen in training; more epochs produces measurably more confident predictions, not just different ones) and `tests/test_chat_engine.py` (4 tests: `predict_intent` returns the right label; returns `None` when the confidence threshold is set impossibly high; `respond` returns a configured reply; `respond` falls back correctly under that same high threshold).

Deliberately used tiny, hand-picked datasets (`[[1,0],[0,1]]`, or six one-word phrases across two intents) instead of the real 562-example `TRAINING_DATA`. Three reasons: speed (no need to retrain on hundreds of examples for every test), obviousness (no ambiguity about what "correct" means for `"hello"` vs. `"bye"`), and independence — a future bug in the real training data (like the `"messages"` collision from the last entry) shouldn't be able to make these tests fail for the wrong reason, or mask a real bug in the classifier itself. Same "one file, one job" principle as before, just applied to test isolation instead of module structure.

Two mistakes caught while writing these, both instructive: asserted `predict_proba(...) == pytest.approx(0.2, ...)` for an input (`[0, 0]`) the model was never trained on — failed immediately, because `0.2` was a guess, not a computed value; there's no principled "correct" answer for an input with no training signal behind it, so the right assertion was the general `0 < x < 1` range check instead of a specific number. Also nearly asserted `predict_proba(...) == 0` directly — same trap as `sigmoid(-10) == 0.0000454` from weeks ago: sigmoid can get arbitrarily close to `0` or `1` but never exactly reaches either, for any finite input, so exact equality against `0` or `1` will always fail regardless of how well-trained the model is.

Total test count: 23, all passing.

## 2026-08-04 — k-fold cross-validation: the single-split number wasn't a fluke, but it was optimistic

Last of the four planned milestones. The question: is the 100/110 (≈91%) single-split accuracy actually representative of the model, or did that particular random 20% happen to be an easy batch?

**A wrong instinct caught before writing any code:** first thought was "just re-run the split with a different random seed each time." Walked through why that's not the same thing as real cross-validation — re-randomizing the seed each round gives *no guarantee* that every example gets tested. By pure chance, some phrase could end up in the test batch three times across five tries, while another never gets tested at all. Real k-fold shuffles the data *once*, cuts it into K fixed chunks, then rotates which chunk plays "test" — no randomness after the initial shuffle, which is what actually guarantees full, even coverage.

Built `chatbot/cross_validation.py`: `k_fold_split` shuffles each intent's examples once (stratified, same principle as `split_by_intent`) and divides into 5 chunks each; `run_k_fold_cross_validation` runs 5 rounds, each time training on 4 chunks and testing on the 5th, rotating which chunk is held out.

Results: **104/115, 106/114, 99/112, 95/111, 94/110** — average **88.6%**, range **85.5%–93.0%**. The fold sizes sum to exactly 562, confirming every example was tested exactly once, as designed. The original single-split 100/110 (≈90.9%) sits near the *top* of this range, not the middle — so it wasn't a lucky fluke exactly, but it was on the optimistic side. **88.6% is the more honest number to trust from here on**, not 91%.

**Takeaway:** a single train/test split is one sample from a distribution of possible splits, not a fixed truth. Averaging several fixes the "is this a fluke" question the way the original held-out split fixed the "is this memorization" question a few milestones back — same underlying discipline (don't trust one measurement) applied one level deeper.

That closes out all four milestones from the original list: expand intents, fix the tokenizer, add unit tests, add cross-validation.

## 2026-08-04 — TF-IDF: a single split said "clear win," cross-validation said "no real difference"

Next step on the roadmap after bag-of-words. Built `chatbot/tfidf_vectorizer.py`: `TfidfVectorizer`, same `fit`/`transform` shape as `BagOfWords`, but `transform` weights each word's count by its idf (`log(total_documents / documents_containing_word)`) instead of returning a raw count — rare words end up weighted more heavily than common ones.

To actually compare it against `BagOfWords` fairly, `IntentClassifierEngine` needed a real change: it used to hardcode `self._vectorizer = BagOfWords()` inside `__init__`, so there was no way to swap it. Added a `vectorizer` constructor parameter (defaulting to `BagOfWords()`, so nothing existing broke) — standard dependency injection, and a good concrete example of *why* that pattern exists: without it, comparing two implementations means editing source code and re-running, not just passing a different argument. Also had to widen `LogisticRegression`'s type hints from `list[int]` to `list[float]`, since `TfidfVectorizer.transform` returns weighted floats while `BagOfWords.transform` returned plain counts — `mypy --strict` caught the mismatch immediately once both vectorizers could reach the same classifier.

**First comparison, one held-out split:** `TfidfVectorizer` 104/110 (94.5%) vs. `BagOfWords` 100/110 (90.9%) — looked like a clear win, a real 3.6-point improvement.

**Then ran the same comparison through full 5-fold cross-validation** — and it reversed:
```
BagOfWords:      88.6% average (85.5%-93.0% range)
TfidfVectorizer: 87.4% average (83.5%-91.2% range)
```
TF-IDF does not actually improve on plain bag-of-words here — if anything it's marginally worse, well within the two models' overlapping noise ranges. The single-split "win" was a lucky draw for TF-IDF (or unlucky for BagOfWords), not a real, reproducible effect.

**Takeaway:** this is the single-split-vs-cross-validation lesson from the k-fold milestone, just caught live instead of hypothetically — a rigorous check didn't just confirm a number was in-range this time, it actually *reversed* a conclusion that looked solid on the surface. A plausible reason TF-IDF didn't help here: the training phrases are short, so a word rarely repeats within one phrase — TF-IDF's main real lever on this data is down-weighting common words like `"open"`, which helps some cases and hurts others in a way that roughly cancels out. Decision: keep `BagOfWords` as the default vectorizer; `TfidfVectorizer` stays in the codebase as a working, tested, fairly-measured alternative, not a replacement — exactly the "preserve the comparison, don't silently swap" approach this was built to support in the first place.
