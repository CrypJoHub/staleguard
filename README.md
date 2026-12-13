# Prove It — HydraDB Hackathon entry (CrypJoHub)

48h: 2026-12-13 04:30 → 2026-12-15 04:30 WAT. $1,000. Build on SelfGraph, pick an industry, beat vector RAG on a public benchmark.

## Industry pick: Finance / crypto token safety (TailScout domain)
Rationale: facts go stale fast and stale = money lost (token "safe" in Nov, rug-pulled in Dec; liquidity locked → unlocked; CEO/team changes). We have domain credibility + real examples from TailScout. Medicine/research are crowded and need expertise we can't claim.

## Benchmark
Primary public benchmark: **CronQuestions** (410k temporal questions over Wikidata subset, Saxena et al. 2021) — sample 500 questions where the same entity/relation has different answers at different times. Fallback: TimeQA (41.2k, Wikipedia) or TempQA-WD (IBM, Wikidata).
Industry layer: build a finance-flavoured temporal corpus from public facts (company CEOs, exchange listings/delistings, token status changes) with dated source passages, questions asking current vs as-of answer.

## Method vs baseline
- **Baseline (vector RAG):** embed all dated passages (sentence-transformers, local), top-k cosine retrieval, answer = most similar passage's fact. Expected failure: retrieves stale passage that "looks right".
- **SelfGraph:** ingest facts as versioned relations with `event_time`, schema `max_count:1` + `contradiction="supersede"`; query `retrieve(entity)` for current, `retrieve(entity, as_of=date)` for historical. No LLM needed for structured facts; LLM extraction optional.
- Same corpus, same questions, same answer extraction for both.

## Metrics
- Current-fact accuracy (headline), as-of accuracy, stale-answer rate (answered with superseded fact), latency, cost/query ($0 local).
- Report table + failure examples with source passages.

## Smoke test (2026-12-12) ✅
`smoke_test.py`: Token HAS_STATUS Safe (2026-11-01) → Rug Pulled (2026-12-01).
Current query → `status:rug`; as_of 2026-11-15 → `status:safe`. PASS.
selfgraph 0.3.0, Kuzu in-memory, venv `../venv`.

## 48h plan
1. H0-6: download CronQuestions sample + build finance corpus (100+ dated fact pairs).
2. H6-18: baseline RAG + SelfGraph pipelines, shared eval harness.
3. H18-36: run benchmark, error analysis, tune schema/retrieval.
4. H36-48: demo UI/report, README results, submit via Discord/Luma instructions.

## Kickoff status (2026-12-13 ~04:30 WAT, H0-6 done early)
- Rules/submission: Luma (https://luma.com/hlswhrnt, 126 going, host Arinjay Wyawhare)
  confirms only tagline + 2026-12-13 04:30 → 2026-12-15 04:30 WAT, online.
  Discord invite landing page shows HydraDB server (1,783 members) but no rules/
  submission format without login/joining — BLOCKER, needs Sethman to check inside
  Discord. Nothing submitted, no accounts created.
- CronQuestions: data_v2.zip downloaded from authors' Drive link (80MB,
  sha256 0a2f77148977afb02a159b23cc942925b9455c98fcbe61ef164706324fd4734e)
  to data/. Contains .pickle files flagged by execution-risk check — NOT unpacked/
  loaded pending Sethman's go-ahead. Finance corpus is primary until then.
- Finance corpus: `build_corpus.py` → 63 entities, 143 dated facts, 143 questions
  (63 current @2025-06-01 snapshot, 80 as-of), data/finance_corpus.jsonl +
  data/questions.jsonl. CEOs/chairs, crypto collapses (Terra/FTX/Celsius/...),
  Ethereum PoW→PoS, Bitcoin halvings, bank failures, delistings.
- Eval harness: `eval_harness.py` → results/results.json. First run:
  TF-IDF vector RAG current 57.1%, as-of 6.3%, stale 70.6% overall;
  entity+date-filtered ablation 100% (hand-built temporal logic);
  SelfGraph supersede 100% current, 100% as-of, 0% stale.
  Limitations: TF-IDF not sentence embeddings yet, templated passages,
  SelfGraph ingests structured facts. Next: embedding baseline (light),
  noisier passages, CronQuestions sample if approved, demo/report.
- Checkpoints: midpoint Mon 2026-12-14 04:30 WAT, final packaging
  Mon 2026-12-14 22:30 WAT (~6h before deadline).
