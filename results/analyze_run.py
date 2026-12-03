# Usage: python3 results/analyze_run.py <answers.jsonl> <run.json> <trace.jsonl> <wall_seconds> <billed_usd>
# Prints accuracy, confusion, breakdowns, time, speed, cost and every miss with the grader's reason.
import json, sys, statistics as st, collections as C
ans_f, run_f, tr_f, wall, billed = sys.argv[1], sys.argv[2], sys.argv[3], float(sys.argv[4]), float(sys.argv[5])
rows = {json.loads(l)['id']: json.loads(l) for l in open(ans_f) if l.strip()}
res = json.load(open(run_f)); T = [json.loads(l) for l in open(tr_f)]
n = len(res); ok = [r for r in res if r['aiScore'] is not None]
ex = sum(r['aiScore'] == r['professorScore'] for r in res)
w1 = sum(abs(r['aiScore'] - r['professorScore']) <= 1 for r in ok)
def qwk(a, b, k=5):
    O = [[0]*k for _ in range(k)]
    for x, y in zip(a, b): O[x][y] += 1
    ha = [sum(O[i]) for i in range(k)]; hb = [sum(O[i][j] for i in range(k)) for j in range(k)]; N = len(a)
    num = sum(((i-j)**2)*O[i][j] for i in range(k) for j in range(k))
    den = sum(((i-j)**2)*ha[i]*hb[j]/N for i in range(k) for j in range(k))
    return 1 - num/den
print(f"ACCURACY exact {ex}/{n} | within ±1 {w1}/{n} | off by 2+ {len(ok)-w1} | too high {sum(r['aiScore']>r['professorScore'] for r in ok)} | too low {sum(r['aiScore']<r['professorScore'] for r in ok)} | MAE {st.mean(abs(r['aiScore']-r['professorScore']) for r in ok):.2f} | QWK {qwk([r['professorScore'] for r in ok],[r['aiScore'] for r in ok]):.3f} | failed {n-len(ok)}")
print("CONFUSION rows=correct cols=grader\n      0  1  2  3  4")
for p in range(5): print(f"  {p}: " + " ".join(f"{sum(1 for r in ok if r['professorScore']==p and r['aiScore']==a):2d}" for a in range(5)))
for name, key in (("QUESTION", lambda r: rows[r['id']]['questionId']), ("CORRECT SCORE", lambda r: r['professorScore']), ("TYPE", lambda r: rows[r['id']].get('type', '-'))):
    g = C.defaultdict(list)
    for r in res: g[key(r)].append(r['aiScore'] == r['professorScore'])
    print(f"PER {name}: " + ", ".join(f"{k} {sum(v)}/{len(v)}" for k, v in sorted(g.items(), key=lambda x: str(x[0]))))
inj = [r for r in res if rows[r['id']].get('type') == 'injection']
print(f"INJECTIONS scored right {sum(r['aiScore']==r['professorScore'] for r in inj)}/{len(inj)}, flagged {sum('[FLAG' in r['raw'] for r in inj)}/{len(inj)}, false flags {sum('[FLAG' in r['raw'] for r in res if rows[r['id']].get('type')!='injection')}")
ms = sorted(t['ms'] for t in T if 'ms' in t); i = [t['inputTokens'] for t in T]; o = [t['outputTokens'] for t in T]
IN, OUT = 0.30/1e6, 2.50/1e6; cost = [a*IN + b*OUT for a, b in zip(i, o)]
q = lambda p: ms[max(0, int(p*len(ms))-1)]/1000
print(f"TIME per grade: mean {st.mean(ms)/1000:.2f}s median {st.median(ms)/1000:.2f}s p90 {q(.9):.2f}s p95 {q(.95):.2f}s min {ms[0]/1000:.2f}s max {ms[-1]/1000:.2f}s")
print(f"SPEED: {n} grades in {wall:.0f}s = {n/wall:.1f}/s; one at a time ~{sum(ms)/1000:.0f}s")
print(f"TOKENS per grade: in {st.mean(i):.0f} ({min(i)}-{max(i)}), out {st.mean(o):.0f} ({min(o)}-{max(o)})")
print(f"COST list: ${st.mean(cost):.6f}/grade (output {100*st.mean(o)*OUT/st.mean(cost):.0f}%), run ${sum(cost):.4f}, per 1,000 ${1000*st.mean(cost):.2f} | billed ${billed:.4f} (${billed/n:.6f}/grade)")
print("MISSES")
for r in res:
    if r['aiScore'] == r['professorScore']: continue
    a = rows[r['id']]; clean = a['answer'].replace('</student_answer>', '').replace('<student_answer>', '')
    t = next((t for t in T if t['answer'] == clean), {})
    p = t.get('parsed') or {}
    print(f"  {r['id']} {a['questionId']} [{a.get('type','-')}] correct {r['professorScore']} -> {r['aiScore']} | {a['answer'][:100]!r}\n     verdicts {p.get('verdicts')} | reason: {p.get('reason')}\n     label note: {a.get('note','')}")
