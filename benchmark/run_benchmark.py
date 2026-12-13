#!/usr/bin/env python3
"""Reproduce StaleGuard benchmark: TF-IDF vector RAG vs supersede semantics.
Stdlib only. Usage: python3 run_benchmark.py  (reads ../data/*.jsonl)
Supersede system mirrors SelfGraph max_count:1 + contradiction='supersede':
current = latest event_time <= snapshot; as-of = latest event_time <= date.
"""
import json, math, re, collections, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
facts = [json.loads(l) for l in open(ROOT/"data/finance_corpus.jsonl")]
qs = [json.loads(l) for l in open(ROOT/"data/questions.jsonl")]

def toks(s): return re.findall(r"[a-z0-9]+", s.lower())
df = collections.Counter()
docs = []
for f in facts:
    t = toks(f["passage"]); docs.append(t)
    for w in set(t): df[w] += 1
N = len(docs)
def vec(t):
    c = collections.Counter(t)
    v = {w: (1+math.log(n)) * math.log((N+1)/(df[w]+1)) for w, n in c.items()}
    norm = math.sqrt(sum(x*x for x in v.values())) or 1
    return {w: x/norm for w, x in v.items()}  # cosine
dvecs = [vec(d) for d in docs]
def rag(q):
    qv = vec(toks(q)); best, bi = -1, 0
    for i, dv in enumerate(dvecs):
        s = sum(qv[w]*dv.get(w, 0) for w in qv)
        if s > best: best, bi = s, i
    return facts[bi]["value"]
def supersede(entity, relation, as_of):
    cand = [f for f in facts if f["entity"] == entity and f["relation"] == relation
             and f["event_time"] <= as_of]
    return max(cand, key=lambda f: f["event_time"])["value"] if cand else None

for name, fn in [("vector_rag_tfidf", lambda q: rag(q["question"])),
                 ("supersede", lambda q: supersede(q["entity"], q["relation"], q["as_of"]))]:
    for kind in ("current", "as_of", "all"):
        sub = [q for q in qs if kind == "all" or q["kind"] == kind]
        ok = sum(fn(q) == q["answer"] for q in sub)
        stale = sum(fn(q) in q["stale_answers"] for q in sub)
        print(f"{name:18} {kind:8} n={len(sub):3} acc={ok/len(sub):.1%} stale={stale/len(sub):.1%}")
