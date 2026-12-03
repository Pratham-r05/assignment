# Results behind REPORT.md

Each run file is a list of `{ id, professorScore, aiScore, raw, ms }`; `professorScore` is the professor's label for
`data/answers.jsonl` and my rubric-based label for the `testsets/` files. `trace.jsonl` files have one line per model call
(prompt, reply, parsed verdicts, score, tokens, time), written with `GRADER_TRACE=<file>`.

| Folder | What it is | Model |
|---|---|---|
| `repeat/` | Original grader, 21 identical runs of the 60 answers (the 54.2% baseline) | Gemini 2.5 Flash-Lite |
| `gemini25-checklist/` | Checklist grader, 2 runs (80.0%: the same-model comparison) | Gemini 2.5 Flash-Lite |
| `band-exp/old-1` | Checklist with yes/no per band, 60 + 70 answers (112/130) | Gemini 3.5 Flash-Lite |
| `band-exp/flags-1,2` | Variant A: yes/no per band, judged on band text only (117/130) | Gemini 3.5 Flash-Lite |
| `band-exp/choice-1,2,3` | Variant B: pick one band (119-122/130). 7 grades in runs 1-2 re-scored from the saved reply after a parser fix (`"rescored": true`) | Gemini 3.5 Flash-Lite |
| `band-exp/fix1-1,2` | **Final grader**: B + the 0-vs-1 rule (124/130, 55/60), with traces | Gemini 3.5 Flash-Lite |
| `holdout/` | Final grader on 100 new answers, 10 workers (95/100). `SUMMARY.md` | Gemini 3.5 Flash-Lite |
| `holdout2/` | Final grader on 100 more new answers, 20 workers (96/100). `SUMMARY.md`, `analysis.txt` | Gemini 3.5 Flash-Lite |

Re-run the analysis of any run:
`python3 results/analyze_run.py <answers.jsonl> <run.json> <trace.jsonl> <wall seconds> <billed USD>`
