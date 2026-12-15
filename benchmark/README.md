# Benchmark reproduction

From the repository root:

```bash
make eval
```

That reruns the full benchmark via `benchmark/run_benchmark.py`
(Python 3 standard library only — nothing to install). Running
`python3 benchmark/run_benchmark.py` directly does the same thing.
The harness reads the corpus and questions shipped in this folder
(`finance_corpus.jsonl`, `questions.jsonl`).

Corpus: 143 dated finance facts, 63 entities, 143 questions
(63 current @ 2025-06-01 snapshot, 80 as-of). `results.json` here is
the original run (SelfGraph 0.3.0 harness).

## Final results

| System | Current accuracy | As-of accuracy | Stale answers |
| --- | ---: | ---: | ---: |
| Vector RAG (TF-IDF) | 57.1% | 6.3% | 70.6% |
| Entity+date-filtered ablation | 100% | 100% | 0% |
| **SelfGraph supersede** | **100%** | **100%** | **0%** |

Reproduced 2026-12-13 with this stdlib harness:
TF-IDF RAG current 57.1%, as-of 7.5%, stale 67.8% overall;
supersede 100% / 100% / 0% stale. The original harness reported
as-of 6.3%, stale 70.6% — small TF-IDF implementation differences,
same conclusion.

Live site: https://staleguard-iota.vercel.app ·
Repository: https://github.com/CrypJoHub/staleguard

## Honest limitations
- Baseline is TF-IDF, not sentence embeddings.
- Passages are templated summaries of public record, snapshot 2025-06-01.
- Supersede/SelfGraph ingests structured facts; extraction from raw text
  is not benchmarked.
- Entity+date-filtered ablation also scores 100%: hand-built temporal
  logic works — the point is SelfGraph provides the semantics natively.
- No tuning against the test questions; failure examples in results.json.
