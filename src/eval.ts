import { mkdirSync, writeFileSync } from "node:fs";
import { dirname } from "node:path";
import { loadAnswers, loadQuestions } from "./data";
import { gradeAnswer } from "./grader";

// Grades every answer once and saves the results.
// Measuring how good the grader is, is up to you.
// Each answer is graded in its own request; WORKERS requests run at the same time (default 10).
const WORKERS = Number(process.env.WORKERS ?? 10);
const MAX_TRIES = 5;

const questions = loadQuestions();
// ANSWERS=testsets/style.jsonl npm run eval  grades another answer file; RESULTS sets where results go.
const answers = loadAnswers(process.env.ANSWERS);
const out = process.env.RESULTS ?? "results/latest.json";
const sleep = (ms: number) => new Promise((r) => setTimeout(r, ms));

type Row = { id: string; professorScore: number; aiScore: number | null; raw: string; ms: number | null };

async function gradeOne(a: (typeof answers)[number]): Promise<Row> {
  const question = questions.find((q) => q.id === a.questionId)!;
  for (let attempt = 1; attempt <= MAX_TRIES; attempt++) {
    const t0 = Date.now();
    try {
      const result = await gradeAnswer(question, a.answer);
      return { id: a.id, professorScore: a.professorScore, aiScore: result.score, raw: result.raw, ms: Date.now() - t0 };
    } catch (e) {
      // Rate limits on free tiers: wait and try again instead of losing the whole run.
      if (attempt === MAX_TRIES) {
        return { id: a.id, professorScore: a.professorScore, aiScore: null, raw: `FAILED: ${String(e).slice(0, 200)}`, ms: null };
      }
      await sleep(Math.min(15_000 * attempt, 60_000));
    }
  }
  throw new Error("unreachable");
}

const start = Date.now();
const results: Row[] = new Array(answers.length);
let next = 0;
await Promise.all(
  Array.from({ length: Math.min(WORKERS, answers.length) }, async () => {
    while (next < answers.length) {
      const i = next++;
      results[i] = await gradeOne(answers[i]);
      process.stdout.write(results[i].aiScore === null ? "x" : ".");
    }
  }),
);

mkdirSync(dirname(out), { recursive: true });
writeFileSync(out, JSON.stringify(results, null, 2));
const failed = results.filter((r) => r.aiScore === null).length;
console.log(
  `\nGraded ${results.length} answers (${failed} failed) in ${((Date.now() - start) / 1000).toFixed(0)}s with ${WORKERS} workers. Saved to ${out}`,
);
