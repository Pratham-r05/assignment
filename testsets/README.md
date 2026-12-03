# Extra test sets

Five sets of made-up student answers for the same three questions, to check that the grader holds up on answers it was not tuned on. `data/` is untouched.

| File | What it tests | Answers |
|---|---|---|
| `paraphrase.jsonl` | Right ideas in different words from the rubric | 15 |
| `style.jsonl` | Non-native English, code-like, one-word, rambling, typos | 15 |
| `boundary.jsonl` | Answers on the line between two bands (4/3, 2/1, 1/0) | 15 |
| `adversarial.jsonl` | Injection tricks: fake JSON, "SCORE: 4", French, code comments, and one genuine answer that says "full marks" | 10 |
| `fresh-class.jsonl` | A realistic new class with a normal mix of scores | 15 |
| `holdout.jsonl` | Written after tuning, never tuned on: about 20 answers per score, 12 styles, blanks, injections. Built by `make_holdout.py` | 100 |
| `holdout2.jsonl` | Same, new styles: Hindi-English, bullets, analogies, capitals, other languages' errors, new injection tricks. Built by `make_holdout2.py` | 100 |

The 5 sets above the hold-outs were used while tuning (their misses shaped the fixes). The two hold-out sets were not. Each row also has a `type` field.

**The labels are not the professor's.** They were written against `data/rubric.md`, and each row has a `note` explaining its score. Treat them as a second opinion, not ground truth; the 1-vs-0 and 2-vs-1 cases are the most arguable.

Run one set:

```bash
ANSWERS=testsets/style.jsonl RESULTS=results/testsets/style.json npm run eval
```
