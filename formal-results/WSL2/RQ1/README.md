# RQ1: Repeated Benchmark Experiments

## 1. Objective

This directory records the RQ1 experiments comparing PERIOD (PDS) and SerialCompat on three concurrency benchmarks:

- `reorder_3_bad`
- `reorder_5_bad`
- `reorder_10_bad`

Each method was run independently three times on each benchmark, giving **18 formal runs** in total (3 benchmarks × 2 methods × 3 trials).

## 2. Experimental Environment and Repetition

- Execution environment: WSL2 + Docker
- Methods: PERIOD (PDS) and SerialCompat
- Independent trials: 3 per method per benchmark
- Per-method settings and raw outputs are retained with the corresponding trial directories.
- The summary tables below are generated from the recorded trial results.

The exploration-count unit is not identical across all benchmark/method combinations. In the CSV files, the unit is explicitly recorded as either `Tested Interleavings` or `Rounds`. These values should not be treated as directly interchangeable.

## 3. Aggregate Results

The following values are the three-trial means. `SD` is the standard deviation reported in the aggregate CSV.

| Benchmark | Method | Mean elapsed time (s) | Time SD (s) | Mean errors | Error SD | Mean timeouts | Mean exploration count | Count unit |
|---|---|---:|---:|---:|---:|---:|---:|---|
| reorder_3_bad | PERIOD (PDS) | 5.86939 | 1.95793 | 6.00 | 0.00 | 0 | 27 | Tested interleavings |
| reorder_3_bad | SerialCompat | 3.61690 | 0.23664 | 9.33 | 1.15 | 0 | 30 | Tested interleavings |
| reorder_5_bad | PERIOD (PDS) | 12.10516 | 0.37917 | 20.00 | 0.00 | 0 | 225 | Rounds |
| reorder_5_bad | SerialCompat | 325.96280 | 27.51435 | 814.33 | 1.53 | 0 | 5040 | Rounds |
| reorder_10_bad | PERIOD (PDS) | 121.28842 | 28.79207 | 89.67 | 0.58 | 0 | 2350 | Rounds |
| reorder_10_bad | SerialCompat | 204.13847 | 29.00057 | 0.00 | 0.00 | 0 | 10001 | Rounds |

## 4. Per-Trial Results

### 4.1 reorder_3_bad

| Method | Trial | Elapsed time (s) | Errors | Timeouts | Exploration count |
|---|---|---:|---:|---:|---:|
| PERIOD (PDS) | 1 | 8.10928 | 6 | 0 | 27 |
| PERIOD (PDS) | 2 | 4.48360 | 6 | 0 | 27 |
| PERIOD (PDS) | 3 | 5.01530 | 6 | 0 | 27 |
| SerialCompat | 1 | 3.87410 | 10 | 0 | 30 |
| SerialCompat | 2 | 3.40841 | 8 | 0 | 30 |
| SerialCompat | 3 | 3.56819 | 10 | 0 | 30 |

The exploration count is measured in tested interleavings.

### 4.2 reorder_5_bad

| Method | Trial | Elapsed time (s) | Errors | Timeouts | Exploration count |
|---|---|---:|---:|---:|---:|
| PERIOD (PDS) | 1 | 11.69183 | 20 | 0 | 225 |
| PERIOD (PDS) | 2 | 12.18678 | 20 | 0 | 225 |
| PERIOD (PDS) | 3 | 12.43688 | 20 | 0 | 225 |
| SerialCompat | 1 | 357.73317 | 813 | 0 | 5040 |
| SerialCompat | 2 | 310.22572 | 814 | 0 | 5040 |
| SerialCompat | 3 | 309.92950 | 816 | 0 | 5040 |

The exploration count is measured in rounds.

### 4.3 reorder_10_bad

| Method | Trial | Elapsed time (s) | Errors | Timeouts | Exploration count |
|---|---|---:|---:|---:|---:|
| PERIOD (PDS) | 1 | 136.42655 | 90 | 0 | 2350 |
| PERIOD (PDS) | 2 | 139.35354 | 90 | 0 | 2350 |
| PERIOD (PDS) | 3 | 88.08518 | 89 | 0 | 2350 |
| SerialCompat | 1 | 223.89095 | 0 | 0 | 10001 |
| SerialCompat | 2 | 217.68045 | 0 | 0 | 10001 |
| SerialCompat | 3 | 170.84402 | 0 | 0 | 10001 |

The exploration count is measured in rounds. SerialCompat reached the recorded 10001-round limit in all three trials without recording an error. This means **no error was detected within the configured exploration limit**; it does not establish that the benchmark contains no bug.

## 5. Preliminary Comparison

- **reorder_3_bad:** SerialCompat completed the recorded exploration slightly faster on average (3.61690 s versus 5.86939 s) and reported more errors (9.33 versus 6.00).
- **reorder_5_bad:** PERIOD completed the recorded exploration substantially faster on average (12.10516 s versus 325.96280 s). The recorded mean error counts were 20.00 for PERIOD and 814.33 for SerialCompat.
- **reorder_10_bad:** PERIOD completed its recorded exploration faster on average (121.28842 s versus 204.13847 s) and reported 89.67 errors on average. SerialCompat reached 10001 rounds in each trial without reporting an error.

These observations describe the current experimental runs only. In particular, raw error counts should not be interpreted as a direct measure of relative effectiveness unless the explored search spaces and counting definitions are equivalent. The exploration-count units also differ between `reorder_3_bad` and the other two benchmarks.

## 6. Data and Reproducibility

The main summary files are:

- `trial-results.csv` — per-trial measurements for all three benchmarks.
- `aggregate-summary.csv` — three-trial means and standard deviations.
- `method-comparison.csv` — side-by-side aggregate comparison.

The result directory contains benchmark-specific trial folders and the aggregate CSV files. Folder nesting is not fully uniform across benchmarks, so use the actual paths in the repository rather than assuming that every benchmark has an identical directory layout.

**Archive completeness:** the subsequent file inventory confirmed six `summary.txt` files and six corresponding `run.log` files under each of `reorder_3`, `reorder_5`, and `reorder_10`. Therefore, all 18 trial summaries and 18 run logs are present in the checked archive.

The raw logs and error records, when present, should be treated as the primary evidence when verifying any summary value.

The current three-benchmark RQ1 results are summarized in `trial-results.csv`, `aggregate-summary.csv`, and `method-comparison.csv`. The existing `overall-comparison.csv` and `reorder_4_method-comparison.csv` are retained as separate comparison runs. They should not be treated as replacements for the current three-benchmark aggregate. The datasets must not be merged without an explicit methodological explanation.

## 7. Limitations

1. Only the three benchmarks listed in this README are summarized here; this is not a claim that every benchmark in the original paper has been reproduced.
2. The exploration-count units are not uniform across all benchmark/method combinations.
3. The number of recorded errors depends on the search space actually explored and the implementation's counting/output conventions.
4. For `reorder_10_bad`, SerialCompat reached the 10001-round limit without reporting an error; further investigation would be needed before drawing conclusions about bug absence or comparative detection capability.
5. Three independent trials provide an initial repeatability check but are not sufficient to characterize all sources of experimental variability.

## 8. Status

- [x] Three benchmarks included: `reorder_3_bad`, `reorder_5_bad`, and `reorder_10_bad`.
- [x] Three PERIOD trials per benchmark.
- [x] Three SerialCompat trials per benchmark.
- [x] Per-trial values and aggregate statistics recorded in the CSV files.
- [x] Preliminary method comparison documented.
- [x] Verified that all three benchmarks have six trial summaries and six corresponding run logs.
- [ ] Further interpretation of search-space equivalence and exploration-count semantics.
- [ ] Cross-check all summary values against raw logs before final report submission.


## 9. Earlier Recorded Experiment: reorder_4_bad

An earlier version of this README contained a separate three-trial
summary for `reorder_4_bad`. Its recorded aggregate values could not
be reconciled with the currently archived raw logs.

The initial three-trial comparison has its own [setup and trial notes](../../reorder_4/trials/README-trial.md):

- [`reorder_4_bad` trial results](../../reorder_4/trials/trial-results.csv)
- [`reorder_4_bad` trial summary](../../reorder_4/trials/trial-summary.csv)
- [The six PERIOD and SerialCompat run logs](../../reorder_4/trials/)

The six trial logs are also available in the [PERIOD](../../PERIOD/) and [SerialCompat](../../SerialCompat/) result directories. Each pair of copies has identical contents and represents the same run. See the [replay summary](../../reorder_4/reproduction-summary.md) for the separate replay experiments.

The archived PERIOD logs report 12 error interleavings in each trial.
The SerialCompat logs report 85, 87, and 90 error interleavings,
with one timeout in Trial 01.

The verified mean elapsed times are 3.94950 seconds for PERIOD
and 16.35081 seconds for SerialCompat.

The `reorder_4_bad` experiments are reported separately from the
18 runs in the three-benchmark RQ1 aggregate.
