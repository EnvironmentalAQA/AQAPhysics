"""Assemble mock papers to the 7408 structure.

Papers 1 and 2 (85 marks): Section A exactly 60 marks (6-12 questions) of written questions on the paper's content (no topic twice where
the bank allows), Section B 25 multiple-choice questions (Paper 2 may draw on Paper 1 content for MCQs when its own pool
runs short, as AQA papers do).  Paper 3 (80 marks): Section A exactly 45 marks of practical / data-analysis questions,
Section B exactly 35 marks on one option; sets are made for each option in turn.
Each section is ordered by difficulty.  Reuse across sets is spread evenly (least-used first); sets are reproducible."""
import random
from collections import Counter
from bank.topics import BY_SLUG, PAPERS, OPTIONS

P1_SECS = {1, 2, 3, 4, 5, 6}
P2_SECS = {7, 8, 9}


def sec(q):
    return BY_SLUG[q.topic]["module"]


def eligible(q, paper):
    if paper == 3:
        return q.kind == "prac" or sec(q) >= 10
    if q.kind == "prac":
        return False
    return sec(q) in (P1_SECS if paper == 1 else P2_SECS)


def pick(pool, target, kmin, kmax, rng, used, min_secs=0, tries=600, maxrep=1):
    """Randomised exact subset-sum (least-used first), keeping only sets that meet the count, repeat and coverage rules."""
    best = None
    for _ in range(tries):
        cands = pool[:]
        rng.shuffle(cands)
        cands.sort(key=lambda q: used[q.id] + rng.random() * 1.5)
        par = [-1] * (target + 1)
        par[0] = -2
        for i, q in enumerate(cands):
            for s in range(target, q.marks - 1, -1):
                if par[s] == -1 and par[s - q.marks] != -1:
                    par[s] = i
        if par[target] == -1:
            return []
        sel, s = [], target
        while s > 0:
            q = cands[par[s]]
            sel.append(q)
            s -= q.marks
        reps = Counter(q.topic for q in sel)
        if not kmin <= len(sel) <= kmax or max(reps.values()) > maxrep:
            continue
        if len({sec(q) for q in sel}) < min_secs:
            continue
        score = sum(used[q.id] for q in sel)
        if best is None or score < best[0]:
            best = (score, sel)
        if best[0] == min(used[q.id] for q in pool) * len(sel):
            break
    if not best:
        return []
    return sorted(best[1], key=lambda q: (q.d, q.marks, q.id))


def best(pool, target, kmin, kmax, rng, used, min_secs=0, reps=(1, 2, 3)):
    for rep in reps:
        sel = pick(pool, target, kmin, kmax, rng, used, min_secs, maxrep=rep)
        if sel:
            return sel
    return []


def pick_mcqs(pool, extra, n, rng, used):
    cands = pool[:]
    rng.shuffle(cands)
    cands.sort(key=lambda m: used[m.id] + rng.random() * 0.8)
    out = cands[:n]
    if len(out) < n:
        more = extra[:]
        rng.shuffle(more)
        more.sort(key=lambda m: used[m.id] + rng.random() * 0.8)
        out += [m for m in more if m not in out][:n - len(out)]
    return sorted(out, key=lambda m: (BY_SLUG[m.topic]["order"], m.d, m.id))


def assemble(paper, n, questions, mcqs, used, option=None, seed=0):
    rng = random.Random(1000 * paper + n + seed + (100 * list(OPTIONS).index(option) if option else 0))
    sections, ms_out = [], []
    if paper in (1, 2):
        pool = [q for q in questions if eligible(q, paper)]
        qs = best(pool, 60, 6, 12, rng, used, min_secs=4 if paper == 1 else 3)
        mp = [m for m in mcqs if BY_SLUG[m.topic]["module"] in (P1_SECS if paper == 1 else P2_SECS)]
        extra = [m for m in mcqs if BY_SLUG[m.topic]["module"] in P1_SECS | {0}] if paper == 2 else []
        ms_out = pick_mcqs(mp, extra, 25, rng, used)
        ok = bool(qs) and len(ms_out) == 25
        sections = [("Section A", 0)]
    else:
        a = best([q for q in questions if q.kind == "prac"], 45, 4, 9, rng, used, reps=(2, 3, 4, 5, 6, 7))
        b = best([q for q in questions if sec(q) == OPTIONS[option] and not q.kind], 35, 4, 7, rng, used)
        qs = a + b
        sections = [("Section A", 0), (f"Section B: {['Astrophysics', 'Medical physics', 'Engineering physics', 'Turning points in physics', 'Electronics'][list(OPTIONS).index(option)]}", len(a))]
        ok = bool(a) and bool(b)
    for x in qs + ms_out:
        used[x.id] += 1
    marks = sum(q.marks for q in qs) + len(ms_out)
    tot = sum(q.marks for q in qs) or 1
    d = round(sum(q.d * q.marks for q in qs) / tot)
    topics = sorted({t for q in qs for t in [q.topic] + q.also}, key=lambda t: BY_SLUG[t]["order"])
    mid = f"P{paper}-{n:02d}" if paper != 3 else f"P3{option}-{n:02d}"
    return {"id": mid, "paper": paper, "n": n, "questions": qs, "mcqs": ms_out, "marks": marks, "sections": sections, "option": option,
            "d": max(1, min(5, d)), "topics": topics, "ok": ok}
