# StaleGuard — Is that fact still true?

**HydraDB Prove It hackathon entry**, built on SelfGraph supersede semantics.

- **Live site:** https://staleguard-iota.vercel.app
- **Repository:** https://github.com/CrypJoHub/staleguard
- **Licence:** MIT (see `LICENSE`)

Vector RAG retrieves passages that *look* right — even after the fact changed.
A token that was "safe" in November and rug-pulled in December still matches
the old passage. StaleGuard stores facts as versioned relations with
`event_time` and **supersede** semantics (SelfGraph `max_count: 1` +
`contradiction="supersede"`): ask what is true **now**, ask what was true
**as of** any date, and get warned when an answer you are holding has been
superseded. The old value is never deleted — it becomes history.

Industry: finance / crypto token safety, where stale facts cost money.

## Final benchmark results

Same corpus, same questions for both systems: **143 dated finance facts,
63 entities, 143 questions** (63 current @ 2025-06-01 snapshot, 80 as-of).
CEOs/chairs, crypto collapses (Terra, FTX, Celsius, …), Ethereum PoW→PoS,
Bitcoin halvings, bank failures, delistings.

| System | Current accuracy | As-of accuracy | Stale answers |
| --- | ---: | ---: | ---: |
| Vector RAG (TF-IDF) | 57.1% | 6.3% | 70.6% |
| Entity+date-filtered ablation* | 100% | 100% | 0% |
| **SelfGraph supersede** | **100%** | **100%** | **0%** |

Original run: `benchmark/results.json` (SelfGraph 0.3.0 harness).
The dependency-free reproduction below prints the same conclusion with small
TF-IDF implementation differences (as-of 7.5%, stale 67.8%).

\* The ablation shows hand-built temporal logic can match — the point is
SelfGraph provides those semantics natively instead of every app rebuilding
them.

## Reproduce it

```bash
make eval
```

That reruns the full benchmark (`benchmark/run_benchmark.py`, Python 3
standard library only — nothing to install). It reads the corpus and
questions shipped in `benchmark/` (`finance_corpus.jsonl`,
`questions.jsonl`) and prints current / as-of / overall accuracy and
stale-answer rate for TF-IDF vector RAG vs supersede semantics.

## Honest limitations

- The baseline is TF-IDF, not sentence embeddings.
- Passages are templated summaries of public record, snapshot 2025-06-01.
- Supersede/SelfGraph ingests structured facts; extraction from raw text is
  not benchmarked.
- The corpus is curated. No tuning against the test questions; failure
  examples are in `benchmark/results.json`.
- "Current" means latest in this corpus, not verified live on-chain.
  Not financial advice.

## Layout

- `index.html`, `data.js` — the live demo site (entity + as-of lookup,
  add-a-fact supersede demo, benchmark table).
- `benchmark/` — reproduction harness, corpus, questions, results.
- `Makefile` — `make eval` reruns the benchmark.
