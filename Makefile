PYTHON ?= python3

.PHONY: eval
eval:
	$(PYTHON) benchmark/run_benchmark.py
