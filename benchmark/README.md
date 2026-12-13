# Benchmark reproduction

```bash
python3 run_benchmark.py   # stdlib only, reads ../data/*.jsonl
```

Corpus: 143 dated finance facts, 63 entities, 143 questions
(63 current @ 2025-06-01 snapshot, 80 as-of). Files here:
`finance_corpus.jsonl`, `questions.jsonl`, `results.json` (original run).

Reproduced 2026-12-13 with this stdlib harness:
TF-IDF RAG current 57.1%, as-of 7.5%, stale 67.8% overall;
supersede 100% / 100% / 0% stale. Original harness
(`../eval_harness.py`, SelfGraph 0.3.0) reported as-of 6.3%,
stale 70.6% — small TF-IDF implementation differences, same conclusion.

## Honest limitations
- Baseline is TF-IDF, not sentence embeddings (planned upgrade).
- Passages are templated summaries of public record, snapshot 2025-06-01.
- Supersede/SelfGraph ingests structured facts; extraction from raw text
  is not benchmarked.
- Entity+date-filtered ablation also scores 100%: hand-built temporal
  logic works — the point is SelfGraph provides the semantics natively.
- No tuning against the test questions; failure examples in results.json.
