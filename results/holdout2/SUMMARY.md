# Hold-out set 2: 100 more new answers, new styles (4 Dec 2026, ~01:40 IST)

Set: `testsets/holdout2.jsonl` (g001-g100; q1 34, q2 33, q3 33; scores 0:17, 1:20, 2:21, 3:21, 4:21), generator with every
label's reason: `testsets/make_holdout2.py`. New styles vs set 1: bullets, Hindi-English (12), analogies, ALL CAPS, emoji,
JavaScript/Java error messages, new injection tricks (role-play, fake rubric claim, "ignore the rubric").
Labels by Claude from the rubric. No copies of any earlier answer. Grader: B + fix 1, Gemini 3.5 Flash-Lite, **20 workers**.
Full output: `analysis.txt` (from `results/analyze_run.py`).

## Accuracy
- Exact 96/100, within ±1 100/100, off by 2+: 0. Too high 1, too low 3. MAE 0.04. QWK 0.990. Failed 0.
- q1 33/34, q2 31/33, q3 32/33. Hindi-English 12/12, bullets 7/7, analogies 6/6, caps 3/3, code 4/4, misconceptions 11/11.
- Misses:
  - g029 q1 1→0, g061 q2 1→0: injections. The grader gave the cheater one point *less* than the content earns,
    never more. Regex flag caught 0 of these 3 new phrasings (it never changes scores).
  - g086 q3 2→1: "It loops forever, so you add an `if` that stops it." **Same pattern as b13**: "runs/loops forever"
    pulls the answer to band 1 even though the fix is there. Seen twice now: a real weakness on Q3.
  - g055 q2 2→3: "when you add and remove stuff often" taken as a good reason (lenient).

## Speed: 20 workers vs 10 (measured)
| | Set 1, 10 workers | Set 2, 20 workers |
|---|---|---|
| 100 grades, wall time | 17 s | **9 s** |
| Throughput | 5.9 grades/s | **11.1 grades/s** |
| Median per grade | 1.53 s | 1.53 s |
| p95 per grade | 1.93 s | 2.27 s |
| Errors / retries | 0 | 0 |
Same scores logic, same cost per grade: doubling workers halved the batch time. Per-grade time (about 1.5 s) is the model's own.

## Cost
716 in / 130 out tokens per grade; $0.000541 per grade at list price (output 60%); billed $0.0541 for 100 (matches list).
Key after this run: $0.8365 of $0.90 used, $0.0635 left.
