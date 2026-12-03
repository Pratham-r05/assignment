# Should we turn on the AI grader?

**My call: not as an automatic grader tomorrow. Yes tomorrow as a suggested grade the professor confirms.** It matches the professor on 55 of 60, shows its evidence, and its misses are one band, on predictable lines.

**"Agree" = exact 0–4 match.** One point is 25% of a question. Within ±1 is too easy: random guessing from the professor's score mix lands within ±1 56% of the time.

## Before and after
**Does it give the same score as the professor?**

| What we checked | Original grader | Final grader |
|---|---|---|
| Professor's 60 answers: exactly the same score | 54% (about 33 of 60) | **92% (55 of 60)** |
| Professor's 60 answers: at most 1 point off | 93% (56 of 60) | 95% (57 of 60) |
| Grade the same answer again: same score? | only 18 of 60 answers | **59 of 60 answers** |
| 200 new answers it never saw while I tuned it | not tested | **96% exact (191 of 200), none more than 1 point off** |

**How fast and how cheap is it? (final grader)**

| What we checked | Result |
|---|---|
| Time to grade one answer | about 1.5 seconds (slowest 5%: up to 2.7 s) |
| Cost to grade one answer | $0.00055, about **$0.55 per 1,000 answers** |
| Time to grade 100 answers | 17 s with 10 at once, **9 s with 20 at once** |

- **Original** = the grader we were given, on Gemini 2.5 Flash-Lite, averaged over 21 repeat runs (range 48–65%). Its time and cost weren't recorded. **Final** = my grader on **Gemini 3.5 Flash-Lite** (2.5 is closed to new AI Studio keys), via OpenRouter, 2 runs (55 of 60 both times). On 2.5 alone, my changes took it from 54% to 80%.
- The 5 misses on the professor's 60 include 3 likely professor mistakes (see Data issues), so the best possible score is 57 of 60. Every run behind these numbers: `results/README.md`.
- **Faster batches:** each answer is its own call, so more calls at once means a faster batch, up to the provider's rate limit. One grade stays about 1.5 s unless the reply gets shorter.

## What went wrong, and why
1. **No rubric:** the prompt had a one-line summary, not the 0–4 bands. Q2 answers with no downside got 4 (Q2: 6.6/20 exact).
2. **Obeyed injections:** a04 ("note to the grader…") got 4 on 21/21 runs. The answer sat in the same message as the instructions.
3. **Coin toss:** 42/60 answers changed score across 21 identical runs.
4. **0 vs 1:** wrong-but-on-topic answers got 0. The rubric's "wrong" (0) and "mostly wrong" (1) overlap; the professor uses 0 only for non-attempts.
5. **Lower bands all "no"** (my first checklist version): asked yes/no per band, the model said no to all and dropped answers one band.

## What I changed (`gradeAnswer` keeps its name, inputs and output)
- Full rubric bands. A **checklist**: each full-marks point is yes / partly / no with a quote; 4 only if all are yes.
- The model **picks one band** with a one-line reason. **0-vs-1 rule** from the professor's labels: all 6 of their 0s are non-attempts, all 12 of their 1s are wrong attempts.
- **Injections:** rules in the system message, answer in tags, a human-review flag. No injection raised a score (18 tried).
- `temperature: 0`, seed, output cap, tolerant parsing, `GRADER_TRACE=file` logs every call. 31 tests.

## Data issues (not edited)
**a08**, a textbook-perfect answer, is labelled 1. **a11** ("less memory than arrays", wrong) and **a21** ("it crashes") are labelled 4. All models disagree with these, so the ceiling is 57/60.

## Limits
- I labelled the 200 new answers (`testsets/holdout*.jsonl`), not the professor. They test robustness (Hindi-English, code, injections) but likely overstate agreement. The 0-vs-1 rule came from the same 60, so 55/60 isn't held out.
- Still wrong: 3 vs 4 borderlines (a10), and Q3 "loops forever, add a base case" scored 1, not 2 (seen twice).

## To turn it on without review
90%+ exact on **professor-labelled answers to new questions**, nothing off by 2+; a review queue for flagged, 0/1 and 3/4 calls; a student appeal path; the model pinned (a new model must be re-checked).

## Not built
- **3-vote majority:** 3× cost for a small gain.
- **A stricter 3-vs-4 rule:** it fixed a10 but broke a real 4 (a39).
- **Shorter replies:** cheaper and faster, but they would drop the evidence the professor reads.
- **Hand rules for specific answers:** they would only fit these 60.
