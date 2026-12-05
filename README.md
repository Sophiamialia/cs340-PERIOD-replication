# CS340 PERIOD Replication

A three-member group project for CS340 Operating Systems, Academic Year 2026–2027.

We reproduced selected experiments across all three research questions in the PERIOD paper and ran a separate worker-count extension. The index below lists the scope, contributors, and evidence for each part.

## Experiment index

- **RQ1: Schedule exploration** (Lin Mengyao). PERIOD and SerialCompat on `reorder_3_bad`, `reorder_5_bad`, and `reorder_10_bad`. [RQ1 results and trial logs](formal-results/WSL2/RQ1/README.md)
- **RQ2: Bug detection** (Li Mengya). Ten trials per method on `reorder_3_bad`, `reorder_4_bad`, `reorder_5_bad`, and `reorder_10_bad`. [RQ2 results and raw archives](formal-results/RQ2/README.md)
- **RQ3: Runtime overhead** (Jiao Yuhan). Native and PERIOD timings on nine synthetic benchmarks. Native, IPB, IDB, and PCT timings on two benchmarks in a separate SCTBench VM. [RQ3 timings, environments, and raw archives](formal-results/RQ3/README.md)
- **Extension: Shared counter** (Jiao Yuhan). 2, 4, and 8 workers, with three trials per setting. [Extension source, results, and raw logs](period-extension/README.md)

## Quick start: validate RQ1, RQ2, and RQ3

These checks use two representative benchmarks. Run the [controlled-scheduling check](#step-1-controlled-scheduling-on-reorder_4_bad) on `reorder_4_bad`, then run the [Native and timing checks](#step-2-native-and-timing-checks-on-reorder_4_bad-and-reorder_5_bad) on `reorder_4_bad` and `reorder_5_bad`.

### Step 1: Controlled scheduling on `reorder_4_bad`

Use an x86-64 Ubuntu machine or VM. The archived trials used Ubuntu 22.04.1 under WSL2, kernel `5.10.16.3-microsoft-standard-WSL2`, and Docker `29.1.3`. The image below pins the original artifact, which contains Ubuntu 18.04.5, Python 3.6.9, and Clang 10.0.0. PERIOD uses the guest kernel. See the [environment record](environment-container.txt) and the [upstream Docker instructions](https://github.com/wcventure/PERIOD#running-on-docker).

If Git and Docker are missing on Ubuntu, install them with `sudo apt update && sudo apt install -y git docker.io`. From an Ubuntu shell, run:

```bash
git clone https://github.com/Sophiamialia/cs340-PERIOD-replication.git
cd cs340-PERIOD-replication
mkdir -p reproduction-output
image=wcventure/period@sha256:8f47d8b9148f2db579627842026e722d0f205ddeab13e70ee41a8df3dbd59fbc
sudo docker pull "$image"
{ grep "^PRETTY_NAME=" /etc/os-release; sudo docker version --format "{{.Server.Version}}"; printf "%s\n" "$image"; git rev-parse HEAD; } > reproduction-output/vm-and-image.log
sudo docker run --rm --privileged \
  --mount "type=bind,src=$PWD,dst=/replication,readonly" \
  --mount "type=bind,src=$PWD/reproduction-output,dst=/results" \
  "$image" bash -c '
    set -euo pipefail
    root=${ROOT_DIR:-/workdir/PERIOD}
    export ROOT_DIR="$root"
    commit=b6f72a7b06d01ffa7114b640312873ec2578a5ea
    test "$(git -C "$root" rev-parse HEAD)" = "$commit"
    git -C "$root" checkout "$commit" -- evaluation/CS/reorder_4
    { grep "^PRETTY_NAME=" /etc/os-release; uname -r; clang --version; python3 --version; git -C "$root" rev-parse HEAD; } | tee /results/environment.log
    cd "$root/evaluation/CS/reorder_4"
    bash ./build.sh 2>&1 | tee /results/build.log
    test -x ./reorder_4_bad
    cp /replication/run_SerialCompat.py "$root/tool/DBDS/run_SerialCompat.py"
    python3 -u "$root/tool/DBDS/run_PDS.py" -y -d 3 -t 5 -f 10000 ./reorder_4_bad \
      2>&1 | tee /results/period.log
    python3 -u "$root/tool/DBDS/run_SerialCompat.py" -y -d 3 -t 5 -f 10000 ./reorder_4_bad \
      2>&1 | tee /results/serialcompat.log
  '
```

The source in the recorded image was PERIOD commit [`b6f72a7`](https://github.com/wcventure/PERIOD/commit/b6f72a7b06d01ffa7114b640312873ec2578a5ea). The steps build one synthetic benchmark from the image and add [`run_SerialCompat.py`](run_SerialCompat.py) beside the upstream runner. The [compatibility patch](serial-compat.patch) records the Python shared-memory changes. Use a disposable Linux VM for the privileged container, as in the upstream setup.

Look for the environment, build, and two runner logs in `reproduction-output/`. The three archived trials each found the first assertion failure at schedule 9 for PERIOD and schedule 47 for SerialCompat, with 100 and 384 schedules respectively. Execution took about 2–6 seconds for PERIOD and 10–29 seconds for SerialCompat in the recorded environment, excluding setup and build. Check the [Paper vs. Ours comparison](formal-results/reorder_4/trials/paper-vs-ours.md) and the [six trial records](formal-results/reorder_4/trials/trial-results.csv) when interpreting differences.

### Step 2: Native and timing checks on `reorder_4_bad` and `reorder_5_bad`

From the same checkout and terminal, follow the [fresh-container commands](formal-results/validation/clean-container-validation.md#repeat-the-checks). They run 100 Native attempts on `reorder_4_bad` for RQ2 and collect ten timings each for Native and PERIOD on `reorder_5_bad` for RQ3. The [validation results and raw logs](formal-results/validation/clean-container-validation.md) document both checks and the controlled runs from Step 1.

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
| Jiao Yuhan | 1240023651 | jiaoyuhan060208 | RQ3 runtime experiments and shared-counter extension |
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
- RQ3: Native/PERIOD timings on nine synthetic benchmarks, plus Native/IPB/IDB/PCT timings for two benchmarks in a separate SCTBench environment.
- Additional `CS.reorder_4_bad` baseline and replay experiments.

The following sections also document the `CS.reorder_4_bad` baseline and replay experiments, with the configurations used for each set of runs.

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

![RQ1 example comparing schedule counts for reorder_4_bad](figures/reorder4-paper-vs-ours.svg)

**Figure 1 — RQ1.** The `reorder_4_bad` comparison is one example from the schedule-exploration work. It uses the paper's Table 2 and three recorded trials per method. Both counts had a sample standard deviation of zero in our trials. See the [detailed paper comparison](formal-results/reorder_4/trials/paper-vs-ours.md) and the [trial CSV](formal-results/reorder_4/trials/trial-results.csv). Regenerate with `python3 scripts/plot_reorder4.py`.

### RQ2 — Bug Detection Comparison

RQ2 contains early and later experiment sets:

- Early three-trial PERIOD-versus-Native experiments on `reorder_3_bad` and `reorder_4_bad`.
- Later ten-trial comparisons of PERIOD, SerialCompat, and Native on `reorder_3_bad`, `reorder_4_bad`, `reorder_5_bad`, and `reorder_10_bad`.

Within the shared attempt limit (27 for `reorder_3_bad`, 100 for the other three benchmarks), PERIOD detected the target assertion failure on all four benchmarks in 10/10 trials each. SerialCompat recorded 10/10 on `reorder_3_bad` and `reorder_4_bad`, and 0/10 on `reorder_5_bad` and `reorder_10_bad`. Native recorded 0/10 on all four benchmarks. In the full runs, SerialCompat recorded 10/10 detections on `reorder_5_bad` and 0/10 on `reorder_10_bad` within the 10,000-schedule limit.

The two experiment sets use their documented configurations and should not be merged as if they were identical experiments.

See the [RQ2 results](formal-results/RQ2/README.md) for configurations and raw logs.

![RQ2 detection counts for four benchmarks and three methods](figures/rq2-detection.svg)

**Figure 2 — RQ2.** The number of trials with a target assertion failure within the same attempt limit per benchmark. See the [RQ2 comparison and primary logs](formal-results/RQ2/README.md#detection-under-a-shared-attempt-limit).

### RQ3 — Runtime Overhead

The table shows the initial two-benchmark Native/PERIOD measurements.

| Benchmark | Native mean (ms) | PERIOD mean (ms) | PERIOD / Native |
|---|---:|---:|---:|
| reorder_5_bad | 6.648 | 17.957 | 2.701x |
| reorder_10_bad | 4.562 | 15.557 | 3.410x |

Each mean is based on 30 subprocess timings. The [RQ3 results and archive index](formal-results/RQ3/README.md) also links seven additional Native/PERIOD benchmark runs, one `reorder_10_bad` repeat, and two SCTBench archives containing Native, IPB, IDB, and PCT measurements. Each environment has its own Native measurements and timing scope.

![RQ3 mean Native and PERIOD execution time for two benchmarks in the Ubuntu guest](figures/rq3-runtime.svg)

**Figure 3 — RQ3.** The chart shows the two initial Ubuntu Native/PERIOD measurements. See the [RQ3 archive index](formal-results/RQ3/README.md#result-archives) for the expanded Ubuntu timings and the separate SCTBench results. Regenerate Figures 2 and 3 with `python3 scripts/plot_rq2_rq3.py`.

### Controlled Extension — Worker Count

A supplementary experiment examined PERIOD's schedule exploration
on a shared-counter program with 2, 4, and 8 workers.
Each worker performs two counter updates under a mutex.
Three independent runs were conducted for each worker setting.

| Workers | Schedules per run | Mean elapsed time (s) | Sample SD (s) | Total timeouts |
|---:|---:|---:|---:|---:|
| 2 | 26 | 1.42502 | 0.47142 | 0 |
| 4 | 364 | 18.21780 | 4.00781 | 0 |
| 8 | 3256 | 245.14873 | 160.90990 | 2 |

All nine runs reported zero error interleavings.
Both timeouts occurred in the second 8-worker run.
The experiment used a separate Ubuntu 22.04.5 environment,
with Linux kernel 6.8.0-149-generic and four visible CPUs.

Increasing worker count also increases the total number of
counter updates. These results therefore describe the tested
program and configuration rather than isolating worker count
as the only changing factor.

The extension results are supplementary and are not merged
with the WSL2 RQ1 benchmark measurements.
Raw logs and per-trial data are archived in `period-extension/`.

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

The worker-count extension used a separate environment and must
not be described as part of the WSL2 hardware configuration:

| Item | Worker-count extension |
|---|---|
| Distribution | Ubuntu 22.04.5 LTS |
| Kernel | 6.8.0-149-generic |
| Architecture | x86_64 |
| Visible CPUs | 4 |
| Memory | 7.8 GiB total |
| Docker version | 29.1.3 |

See `period-extension/environment.txt` for the recorded details.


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

The repository organizes formal results and supplementary
experiments as follows:

```text
formal-results/
├── PERIOD/
│   ├── trial01/
│   ├── trial02/
│   └── trial03/
├── SerialCompat/
│   ├── trial01/
│   ├── trial02/
│   └── trial03/
├── WSL2/
│   ├── PERIOD/
│   ├── SerialCompat/
│   └── RQ1/
│       ├── README.md
│       ├── trial-results.csv
│       ├── aggregate-summary.csv
│       ├── method-comparison.csv
│       ├── overall-comparison.csv
│       ├── reorder_3/
│       ├── reorder_5/
│       └── reorder_10/
├── RQ2/
│   ├── README.md
│   ├── rq2-reorder3-results.GlycQJ.tar.gz
│   ├── rq2-results.XT5SKx.tar.gz
│   ├── rq2-reorder3-4-ten-trials.TiDBkI.tar.gz
│   ├── rq2-reorder5-ten-trials.nffwvi.tar.gz
│   └── rq2-reorder10-ten-trials.1TfDzW.tar.gz
├── RQ3/
│   ├── README.md
│   ├── batch-1/
│   ├── batch-2/
│   ├── batch-3/
│   ├── pin-2.12-linux-6.8.png
│   ├── reorder_10_bad/
│   ├── rq3-figure7-results.9MOrBe.tar.gz
│   ├── rq3-reorder10-formal-20261205-062543.tar.gz
│   ├── rq3-reorder5-formal-20261205-052101.tar.gz
│   └── summary.txt
├── reorder_4/
│   ├── baselines/
│   ├── replay/
│   └── trials/
└── validation/

period-extension/
├── README.md
├── environment.txt
├── results.csv
├── thread_scale.c
└── formal-logs/

```

The [SerialCompat runner](run_SerialCompat.py), [compatibility patch](serial-compat.patch), and [environment snapshot](environment-container.txt) are available at the repository root. See the [RQ1 notes](formal-results/WSL2/RQ1/README.md#9-earlier-recorded-experiment-reorder_4_bad) for the initial trials and the [validation index](formal-results/validation/README.md) for setup and fresh-container checks.

## 10. Limitations and Future Work

The experiments provide evidence for several selected aspects of
PERIOD, but they do not constitute a complete reproduction of the
original paper.

1. **Partial benchmark coverage:** RQ1 covers three selected
   benchmarks and RQ2 covers four selected benchmarks. RQ3
   contains Native/PERIOD timings on nine synthetic benchmarks
   and Native/IPB/IDB/PCT timings on two benchmarks in a separate environment.
   Full coverage of the paper's benchmarks and methods remains open.

2. **SerialCompat implementation:** SerialCompat is an adapted
   compatibility implementation rather than an unmodified
   execution of the original Serial artifact. Its equivalence
   to the original experimental setup has not been fully established.

3. **Different search bounds:** The PERIOD and SerialCompat
   runners translate depth arguments into period bounds differently.
   Identical command-line depth values do not necessarily represent
   equivalent search spaces.

4. **Limited repetitions:** The current RQ1 repeated benchmark
   experiments contain three independent trials per method and
   benchmark. These trials provide an initial repeatability check
   but do not characterize all experimental variability.

5. **Exploration-count semantics:** Exploration counts are not
   uniform across all benchmark and method combinations.
   Tested interleavings, rounds, schedules, and error interleavings
   must not be treated as interchangeable measurements.

6. **Bounded Native experiments:** Native did not observe the
   target failure within the recorded execution budgets.
   This does not prove that the failure is impossible under
   Native execution.

7. **Replay stability:** The selected reorder_4_bad replay tests
   reproduced assertion failures for schedules 47 and 80,
   but not for schedules 222 and 349. These selected outcomes
   do not establish an overall theoretical reproduction probability.

8. **Runtime measurement scope:** RQ3 measures subprocess timing
   according to its documented measurement procedure.
   Its results should be interpreted with the included process
   launch and execution overhead and the excluded measurement stages.

9. **Different environments:** The WSL2 RQ1 experiments and the
   VirtualBox-based experiments were conducted in different
   environments. Their absolute runtimes should not be compared
   as measurements from an identical machine configuration.

10. **Worker-count extension:** The extension uses one
    shared-counter program. Each worker performs two counter
    updates, so increasing worker count also increases total work.
    Its results cannot be generalized to arbitrary workloads or
    interpreted as a pure worker-count effect.

11. **PCT compatibility:** The recorded Pin 2.12 startup check
    failed on the documented Linux 6.8 kernel, so this attempt
    did not produce a valid PCT timing result.

Future work should prioritize validation of the SerialCompat
adaptation, additional independent repetitions, clearer comparison
of search-space semantics, and extension experiments on additional
workloads with controlled total work.

## 11. Contributions and AI Usage

### Individual Contributions

| Team Member | Student ID | Recorded Contribution |
|---|---|---|
| Li Mengya | 1240035896 | RQ2 experimental work and result documentation |
| Jiao Yuhan | 1240023651 | RQ3 runtime experiments, shared-counter extension, and result documentation |
| Lin Mengyao | 1240020457 | RQ1 repeated benchmark experiments, repository documentation, and result organization |

The table summarizes the main contributions recorded in the
repository. It does not claim to be an exhaustive record of
every collaborative task. Final contribution descriptions
should be confirmed by all team members.

### AI Usage

AI assistance was used for:

- Environment setup and troubleshooting.
- Experimental workflow guidance.
- Debugging and compatibility adaptation support.
- Analysis and organization of experimental results.
- Documentation drafting, review, and formatting.
- Drafting the quick-start instructions, the RQ2/RQ3 validation script, and the figure-generation scripts.

All team members remain responsible for the correctness,
reproducibility, and final submission of the project.

## 12. Attribution and Licensing

The original PERIOD tool, benchmarks, and documentation are credited to their respective authors.

Original source code and upstream materials remain subject to their respective licenses. Relevant license notices and source information are preserved in this repository.
