# RQ2 — Bug Detection Comparison on Selected SCTBench Benchmarks

We compared PERIOD with Native execution on one SCTBench benchmark in the same VirtualBox and Docker environment. Each method had three trials, with a budget of 100 test executions per trial and a five-second timeout per execution. PERIOD's initialization dry run was excluded from the test budget.

| Method | Trials that detected the target assertion failure | First detection in each trial | Timeouts by trial |
|---|---:|---|---|
| PERIOD | 3/3 | 9, 9, 9 | 1, 0, 0 |
| Native | 0/3 | Not observed in any trial | 0, 0, 0 |

Native completed all 300 attempts with normal exits. Under this benchmark and test budget, PERIOD detected the target assertion failure in all three trials, while Native did not observe it.

The raw PERIOD logs, Native per-attempt logs, and result tables are in [the RQ2 archive](rq2-results.XT5SKx.tar.gz).

## `CS.reorder_3_bad`

We ran three trials per method in the same VirtualBox and Docker environment, with a limit of 100 test executions per trial and a five-second timeout per execution.

| Method | Executions per trial | Trials detecting the target assertion failure | First detection by trial | Timeouts |
|---|---:|---:|---|---:|
| PERIOD | 27 | 3/3 | 6, 6, 6 | 0 |
| Native | 100 | 0/3 | Not observed | 0 |

Native also did not observe the target assertion failure in the first 27 attempts of any trial. The [three-thread experiment archive](rq2-reorder3-results.GlycQJ.tar.gz) contains the build log, PERIOD logs, and per-attempt Native records.

## Ten-trial comparison on `reorder_3_bad` and `reorder_4_bad`

We ran ten trials per method on each benchmark. PERIOD and SerialCompat detected the target assertion failure in all ten trials on both benchmarks. PERIOD first detected it at execution 6 on `reorder_3_bad` and execution 9 on `reorder_4_bad` in every trial. Native did not observe the target failure in 1,000 executions per benchmark.

PERIOD and SerialCompat used a limit of 10,000 schedules per trial. Native used 100 executions per trial. Each test execution had a five-second timeout.

The [ten-trial archive](rq2-reorder3-4-ten-trials.TiDBkI.tar.gz) contains the per-trial CSV summaries and raw logs for all three methods.

## Ten-trial comparison on `reorder_5_bad`

| Method | Executions per trial | Trials detecting the target failure within the first 100 executions | Trials detecting it across the full run | First detection | Total timeouts |
|---|---:|---:|---:|---|---:|
| PERIOD | 225 | 10/10 | 10/10 | 12 in nine trials, 17 in one | 0 |
| SerialCompat | 5,040 | 0/10 | 10/10 | 283 in seven trials, 165, 272, and 284 once each | 7 |
| Native | 100 | 0/10 | 0/10 | Not observed | 0 |

SerialCompat trials 9 and 10 ran after a VM reboot under the same Linux kernel version (`7.0.0-44-generic`). The [five-thread archive](rq2-reorder5-ten-trials.nffwvi.tar.gz) contains the raw logs, Native result tables, build log, and restart record.

### `reorder_10_bad` — Ten-trial comparison

We ran ten trials per method in the PERIOD Docker container on an Ubuntu VirtualBox guest.

| Method | Test attempts per trial | Trials detecting the target assertion failure within the first 100 attempts | First detection | Total timeouts across ten trials |
| --- | ---: | ---: | --- | ---: |
| PERIOD | 2,350 | 10/10 | Schedule 27 in every trial | 6 |
| SerialCompat | 10,000 | 0/10 | Not observed within 10,000 schedules per trial | 21 |
| Native | 100 | 0/10 | Not observed within 100 executions per trial | 0 |

The first 100 attempts provide a common comparison window. SerialCompat also did not observe the target assertion failure in its full 10,000-schedule budget. Its raw logs report `Round = 10001` because `test 10001: End Testing!` marks the end of the run. The CSV records both the raw round counter and the actual number of scheduled attempts.

The SerialCompat batch resumed after container interruptions. The results include ten completed trials.

- [Per-trial summary CSV](rq2-reorder10-trial-summary.csv)
- [Raw logs archive](rq2-reorder10-ten-trials.1TfDzW.tar.gz)
