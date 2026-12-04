# CS340 PERIOD Replication

A three-member group project for CS340 Operating Systems, Academic Year 2026–2027.

## 1. Selected Paper

**Controlled Concurrency Testing via Periodical Scheduling**

Cheng Wen, Mengda He, Bohao Wu, Zhiwu Xu, and Shengchao Qin.
ICSE 2022.

- Paper: https://wcventure.github.io/pdf/ICSE2022_PERIOD.pdf
- Original repository: https://github.com/wcventure/PERIOD
- DOI: https://doi.org/10.1145/3510003.3510178

This repository documents our replication experiments. The original PERIOD tool and benchmarks are credited to their authors.

## 2. Team Members

| Full Name | Student ID | GitHub Username | Recorded Contribution |
|---|---|---|---|
| Li Mengya | 1240035896 | Sophiamialia | RQ2 experiments |
| Jiao Yuhan | 1240023651 | jiaoyuhan060208 | RQ3 runtime experiments |
| Lin Mengyao | 1240020457 | lynn060104 | RQ1 repeated benchmark experiments |

The table summarizes contributions documented in the repository.
It does not replace the team's agreed division of responsibilities.

## 3. Replication Objectives

The project aims to:

1. Reproduce selected concurrency bug detection results reported in the PERIOD paper.
2. Compare PERIOD with a Serial compatibility implementation on selected benchmarks.
3. Conduct a controlled extension experiment.
4. Document experimental configurations, results, limitations, and deviations from the original paper.

The repository now contains several experimental result sets:

- RQ1: PERIOD and SerialCompat repeated experiments on `reorder_3_bad`, `reorder_5_bad`, and `reorder_10_bad`.
- RQ2: Bug-detection comparisons involving PERIOD, SerialCompat, and Native execution.
- RQ3: Runtime-overhead measurements on `reorder_5_bad` and `reorder_10_bad`.
- Additional `CS.reorder_4_bad` baseline and replay experiments.

The following sections preserve the earlier `CS.reorder_4_bad` experiment records as historical experimental evidence. They should not be confused with the newer RQ1-RQ3 result sets.

## 3.1 Current Experimental Results

### RQ1 — Repeated Benchmark Experiments

The WSL2 result set contains three independent trials for each method on each of three benchmarks.

| Benchmark | Method | Mean elapsed time (s) | Mean errors | Mean timeouts |
|---|---|---:|---:|---:|
| reorder_3_bad | PERIOD (PDS) | 5.86939 | 6.00 | 0 |
| reorder_3_bad | SerialCompat | 3.61690 | 9.33 | 0 |
| reorder_5_bad | PERIOD (PDS) | 12.10516 | 20.00 | 0 |
| reorder_5_bad | SerialCompat | 325.96280 | 814.33 | 0 |
| reorder_10_bad | PERIOD (PDS) | 121.28842 | 89.67 | 0 |
| reorder_10_bad | SerialCompat | 204.13847 | 0.00 | 0 |

The RQ1 archive contains 18 run logs and 18 corresponding summary files. Exploration-count units differ between benchmarks, so raw counts should not be directly compared without considering their definitions.

Detailed results: `formal-results/WSL2/RQ1/README.md`.

### RQ2 — Bug Detection Comparison

The ten-trial comparison on `reorder_3_bad` and `reorder_4_bad` records that PERIOD and SerialCompat detected the target assertion failure in all ten trials on both benchmarks. Native did not observe the target failure in 1,000 executions per benchmark.

See `formal-results/RQ2/README.md` for the configurations and archived results.

### RQ3 — Runtime Overhead

| Benchmark | Native mean (ms) | PERIOD mean (ms) | PERIOD / Native |
|---|---:|---:|---:|
| reorder_5_bad | 6.648 | 17.957 | 2.701x |
| reorder_10_bad | 4.562 | 15.557 | 3.410x |

Each mean is based on 30 subprocess timings. The timing scope and limitations are documented in `formal-results/RQ3/README.md`.

### Interpretation

These experiments cover different benchmarks, execution environments, and measurement scopes. Their results should be interpreted separately according to the corresponding experimental configurations. They do not establish a complete reproduction of every result in the original paper.

## 4. Experimental Environment

| Item | Configuration |
|---|---|
| Host OS | Windows 11 |
| Linux environment | WSL2 |
| Distribution | Ubuntu 22.04.1 LTS |
| Architecture | x86_64 |
| CPU | 12th Gen Intel Core i5-1230U |
| Logical CPUs | 12 |
| Available memory | Approximately 7.6 GiB |
| Docker version | 29.1.3 |
| Container OS | Ubuntu 18.04.5 LTS |
| Python version | 3.6.9 |
| Clang version | 10.0.0 |
| Container name in the recorded environment snapshot | eager_ramanujan |
| Docker image | period:latest |

Upstream source commit:

`b6f72a7b06d01ffa7114b640312873ec2578a5ea`

The container shares the WSL2 Linux kernel.

Detailed environment information is available in `environment-container.txt`.

## 5. Benchmark and Experimental Configuration

Benchmark: `CS.reorder_4_bad`

Working directory:

`/workdir/PERIOD/evaluation/CS/reorder_4`

### PERIOD

```bash
python3 -u /workdir/PERIOD/tool/DBDS/run_PDS.py \
-y -d 3 -t 5 -f 10000 ./reorder_4_bad
```

### Serial Compatibility

```bash
python3 -u /workdir/PERIOD/tool/DBDS/run_SerialCompat.py \
-y -d 3 -t 5 -f 10000 ./reorder_4_bad
```

Experimental parameters:

- Bug depth argument: 3
- Per-execution timeout: 5 seconds
- Schedule budget: 10000
- Independent trials: 3 per method

The Serial compatibility runner is an adapted implementation, not the unmodified original Serial artifact.

The two runners translate their depth arguments into period bounds differently. Equal command-line depth values do not necessarily represent identical search bounds.

## 6. Experimental Results

### 6.1 PERIOD

Three independent trials were conducted.

| Metric | Trial 01 | Trial 02 | Trial 03 |
|---|---:|---:|---:|
| Total schedules | 100 | 100 | 100 |
| First error schedule | 9 | 9 | 9 |
| Error interleavings | 12 | 12 | 12 |
| Timeouts | 0 | 0 | 0 |
| Elapsed time (s) | 5.52715 | 2.15610 | 4.16526 |

Mean elapsed time: 3.94950 seconds.

Sample standard deviation: 1.69585 seconds.

PERIOD consistently detected its first error at schedule 9 in all three trials.

### 6.2 Serial Compatibility

Three independent trials were conducted.

| Metric | Trial 01 | Trial 02 | Trial 03 |
|---|---:|---:|---:|
| Total schedules | 384 | 384 | 384 |
| First error schedule | 47 | 47 | 47 |
| Error interleavings | 85 | 87 | 90 |
| Timeouts | 1 | 0 | 0 |
| Elapsed time (s) | 28.28271 | 10.12333 | 10.64638 |

Mean elapsed time: 16.35081 seconds.

Sample standard deviation: 10.33664 seconds.

One timeout was observed in Trial 01. Its cause has not been independently established.

### 6.3 Comparison Between Methods

| Metric | PERIOD | Serial Compatibility |
|---|---:|---:|
| Mean elapsed time (s) | 3.94950 | 16.35081 |
| Total schedules per trial | 100 | 384 |
| Mean error interleavings | 12.00 | 87.33 |
| Total timeouts across trials | 0 | 1 |

PERIOD detected the first error earlier and completed the configured search in less time in these experiments.

However, the two implementations explored different numbers of schedules and use different period-bound translations. Therefore, these measurements should not be interpreted as a fully controlled performance comparison.

## 7. Comparison with the Original Paper

The paper reports the following results for `CS.reorder_4_bad` in Table 2.

| Metric | PERIOD Paper | PERIOD Ours | Serial Paper | Serial Compatibility Ours |
|---|---:|---:|---:|---:|
| Schedules to first bug | 9 | 9 | 37 | 47 |
| Total schedules | 100 | 100 | 384 | 384 |
| Buggy schedules / Error interleavings | 12 | 12 | 90 | 87.33 (mean) |

Observations:

1. PERIOD reproduced the reported first-error schedule and total schedule count.
2. PERIOD detected 12 error interleavings in every trial, numerically matching the paper's 12 buggy schedules.
3. The exact equivalence between error interleavings and buggy schedules has not been independently established.
4. Serial compatibility reproduced the total schedule count but detected its first error at schedule 47 rather than schedule 37.
5. Serial compatibility produced 85, 87, and 90 error interleavings, compared with 90 buggy schedules reported in the paper.

The paper reports 10 invocations for each compared technique on each program, whereas our current experiments contain three independent trials per method.

Therefore, this work is a partial reproduction of the selected benchmark, not a complete reproduction of all results in Table 2.

## 8. Baseline Comparison and PDS Replay

### 8.1 Baseline Comparison

Two saved baseline error sets were compared.

| Metric | Original Baseline | New Baseline |
|---|---:|---:|
| Error schedules | 86 | 91 |

The comparison identified:

- Common schedule IDs: 85
- Identical interleaving records among common IDs: 85
- Original-only schedule: 349
- New-only schedules: 80, 112, 113, 154, 184, 222

All 85 common schedule IDs contained identical saved interleaving records.

### 8.2 Final PDS Replay Results

Four selected schedules were independently tested five times each using PDS replay.

| Schedule | Assertion-Failure Reproductions | Attempts | Observed Rate |
|---|---:|---:|---:|
| 47 | 5 | 5 | 100% |
| 80 | 5 | 5 | 100% |
| 222 | 0 | 5 | 0% |
| 349 | 0 | 5 | 0% |
| Total | 10 | 20 | 50% |

Schedules 47 and 80 reproduced the assertion failure in all five attempts.

Schedules 222 and 349 entered the reproduction phase but did not reproduce the assertion failure in any of the five attempts.

These results distinguish scan-time error detection from independent replay stability. The observed rates apply only to the four selected schedules in the current experimental environment and should not be interpreted as theoretical probabilities or the overall detection rate of PERIOD.


Additional exit-status diagnostics were conducted separately
for Schedules 222 and 349 using the debug PDS script.

Both schedules completed five diagnostic runs. All ten target
process executions returned exit code 0, and no assertion
failure was observed.

The diagnostic logs are archived under:

- replay/diagnostic/schedule-222/
- replay/diagnostic/schedule-349/

These supplementary diagnostic runs do not change the
20 formal replay attempts reported above.


The 20 final replay logs are archived under:

- `formal-results/reorder_4/replay/final/schedule-47/`
- `formal-results/reorder_4/replay/final/schedule-80/`
- `formal-results/reorder_4/replay/final/schedule-222/`
- `formal-results/reorder_4/replay/final/schedule-349/`

Each directory contains five attempt logs. The corresponding replay inputs are archived under `formal-results/reorder_4/replay/inputs/`.

SHA256 checks confirmed matching log hashes within each five-attempt schedule group.

## 9. Reproducibility and Data Organization

Formal experiment logs are archived under:

```text
formal-results/
├── PERIOD/
│   ├── trial01/run.log
│   ├── trial02/run.log
│   └── trial03/run.log
│
├── SerialCompat/
│   ├── trial01/run.log
│   ├── trial02/run.log
│   └── trial03/run.log
│
└── reorder_4/
    ├── baselines/
    │   ├── original/Errors/
    │   └── new-baseline/Errors/
    │
    ├── replay/
    │   ├── schedule-47.log
    │   ├── schedule-80.log
    │   ├── schedule-222.log
    │   └── schedule-349.log
    │
    ├── baseline-comparison.md
    └── reproduction-summary.md
```

Additional experiment records include:

- `trial02-03-summary.md`
- `paper-vs-ours.md`
- `trial-results.csv`
- `trial-summary.csv`
- `analyze_results.py`
- `serial-compat.patch`
- `environment-container.txt`

The raw logs and saved error schedules are retained to support result verification.

## 10. Limitations and Future Work

The current experiments have several limitations:

1. Only one benchmark, `CS.reorder_4_bad`, has been formally evaluated.
2. The Serial implementation is an adapted compatibility version rather than the original unmodified artifact.
3. The two runners do not necessarily use equivalent period bounds.
4. The current repeated experiments contain three trials per method rather than the 10 invocations reported in the paper.
5. The equivalence between error interleavings and buggy schedules remains unverified.
6. Some saved schedules did not reproduce consistently during independent PDS replay.
7. Further experiments are required to investigate the differences between our results and the paper.

Future work will focus on additional benchmark validation, further investigation of replay stability, and the controlled extension experiment.

## 11. Contributions and AI Usage

Individual responsibilities and contributions will be documented by the project team.

AI assistance was used for environment troubleshooting, experimental workflow guidance, compatibility adaptation support, and documentation drafting.

Team members remain responsible for understanding, reviewing, and validating the experimental commands, code modifications, and reported results.

## 12. Attribution and Licensing

The original PERIOD tool, benchmarks, and documentation are credited to their respective authors.

Original source code and upstream materials remain subject to their respective licenses. Relevant license notices and source information are preserved in this repository.
