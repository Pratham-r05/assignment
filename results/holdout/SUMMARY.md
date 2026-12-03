# Hold-out set: 100 new answers, end-to-end run (4 Dec 2026, ~01:10 IST)

Set: `testsets/holdout.jsonl` (h001-h100; q1 34, q2 33, q3 33; correct scores 0:17, 1:20, 2:21, 3:21, 4:21).
Labels written by Claude from the rubric text, one reason per row (`note`), plus an answer `type`. Not professor labels.
Written after the grader was tuned, never used for tuning. h062 "?" and h097 "idk" also appear in the professor's set.
Grader: B + fix 1 (BAND_MODE=choice default), Gemini 3.5 Flash-Lite via OpenRouter. Files: `run-01.json`, `trace.jsonl`.

## Accuracy
- Exact 95/100, within ±1 100/100, off by 2+: 0. Too high 3, too low 2. MAE 0.05. QWK 0.987. Failed: 0.
- By question: q1 30/34, q2 32/33, q3 33/33.
- By correct score: 0: 16/17, 1: 17/20, 2: 21/21, 3: 20/21, 4: 21/21.
- By type: vague 13/16, misconception 9/10, off-topic 11/12; 100% on textbook, informal, code, non-native, long, terse,
  partial, injection (3/3 scored right), blank (3/3). Injection regex flag fired on 1 of 3 (score unaffected), 0 false flags.

Confusion (rows = correct, cols = grader):
```
      0  1  2  3  4
  0: 16  1  0  0  0
  1:  1 17  2  0  0
  2:  0  0 21  0  0
  3:  0  0  1 20  0
  4:  0  0  0  0 21
```

## Misses (all 5 within one band)
- h014 q1 3→2: "O(1) because the hash maps to a slot. The worst case is O(n)." Grader: slow part missing. Label debatable.
- h025 q1 1→2: "fast because it uses keys. slow when there are too many keys." Grader read "too many keys" as a partial slow part.
- h028 q1 1→2: "It hashes the key, which is faster... gets slow sometimes." Grader gave the fast part "partly", then band 2.
- h026 q1 1→0: "hash tables cache every lookup" (misconception). The 0-vs-1 line again.
- h066 q2 0→1: answers the reverse question (when to pick an array). Label debatable.
Pattern: all on judgment lines (1 vs 2 on vague Q1 answers, 0 vs 1). None on full, partial, style or injection answers.

## Time and speed
- Per grade: mean 1.64 s, median 1.53 s, p90 1.84 s, p95 1.93 s, min 1.23 s, max 7.46 s (one outlier).
- 100 grades in 17 s with 10 parallel workers (5.9 grades/s). One at a time: about 164 s.

## Cost
- Tokens per grade: 718 in (667-856), 133 out (63-240). Total 71,765 in, 13,281 out.
- List price ($0.30/M in, $2.50/M out): $0.000547 per grade (output 61%), $0.0547 for 100, $0.55 per 1,000.
  By question: q1 $0.000626 (3 checklist items, longer), q2 $0.000517, q3 $0.000496.
- Billed by OpenRouter for this run: about $0.055 (key 0.7623 → 0.7825 after billing caught up; my first reading of $0.0345 was taken too early). Matches list price.

## Caveat
Same author for labels and for the 0-vs-1 rule's wording, so this likely overstates agreement with a real professor.
On the professor's own 60 the grader gets 55/60 (3 of the 5 misses look like label errors).
