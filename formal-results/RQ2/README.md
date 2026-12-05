
# RQ2 — Bug Detection on Selected SCTBench Benchmarks

**Contributor** · 李梦雅（1240035896）

We completed ten trials per method on four SCTBench benchmarks: `reorder_3_bad`, `reorder_4_bad`, `reorder_5_bad`, and `reorder_10_bad`. PERIOD detected the target assertion failure in all ten trials on each benchmark. Under the same per-benchmark attempt limit, SerialCompat detected it on `reorder_3_bad` and `reorder_4_bad`, and Native did not observe it on any of the four benchmarks.

## Experimental setup

- **Environment** — Ubuntu running in VirtualBox, with the PERIOD tool in a Docker container.
- **Methods** — PERIOD, SerialCompat (our compatibility-adapted serial scheduler), and Native (ordinary OS scheduling).
- **Budgets** — PERIOD and SerialCompat used a schedule limit of 10,000 per trial and search depth 3. Native ran 100 times per trial. Each test had a five-second timeout. Scheduler initialization runs are outside the numbered test counts.
- **Outcome** — A trial counts as a detection if at least one test reports the target assertion failure. Timeouts are counted separately.

## Detection under a shared attempt limit

For each benchmark, we compare the same number of attempts across all three methods. `reorder_3_bad` uses the first 27 attempts because PERIOD completed 27 schedules per trial. The other benchmarks use the first 100 attempts. Each cell shows how many of the ten trials detected the target failure within that window.

| Benchmark | Attempts per trial compared | PERIOD | SerialCompat | Native |
| --- | ---: | ---: | ---: | ---: |
| `reorder_3_bad` | 27 | 10/10 | 10/10 | 0/10 |
| `reorder_4_bad` | 100 | 10/10 | 10/10 | 0/10 |
| `reorder_5_bad` | 100 | 10/10 | 0/10 | 0/10 |
| `reorder_10_bad` | 100 | 10/10 | 0/10 | 0/10 |

## Full-run results

First detection is the 1-based schedule index. Native completed 100 attempts per trial on each benchmark and recorded zero target failures and zero timeouts in 1,000 attempts per benchmark.

| Benchmark | PERIOD attempts per trial | PERIOD first detection | SerialCompat attempts per trial | SerialCompat first detection | Timeouts across ten trials (PERIOD / SerialCompat) |
| --- | ---: | --- | ---: | --- | ---: |
| `reorder_3_bad` | 27 | 6 in all 10 trials | 30 | 8 once and 10 nine times | 0 / 0 |
| `reorder_4_bad` | 100 | 9 in all 10 trials | 384 | 47 eight times, 48 and 52 once each | 0 / 0 |
| `reorder_5_bad` | 225 | 12 nine times and 17 once | 5,040 | 283 seven times, 165, 272, and 284 once each | 0 / 7 |
| `reorder_10_bad` | 2,350 | 27 in all 10 trials | 10,000 | Not observed in any trial | 6 / 21 |

SerialCompat detected the failure in all ten full trials of `reorder_5_bad`, with its earliest detection at schedule 165. On `reorder_10_bad`, SerialCompat reached the 10,000-schedule limit in every trial. Its raw logs show `Round = 10001` because `test 10001: End Testing!` is the end-of-run marker. The table counts the 10,000 schedule entries with a schedule payload.

## Scope and run notes

- The comparison covers four selected SCTBench benchmarks and three methods in our environment. A shared attempt limit compares detection within a fixed number of tests. It does not equalize elapsed time or the distribution of schedules tested.
- On `reorder_5_bad`, SerialCompat trials 9 and 10 ran after a VM reboot with the same recorded kernel version (`7.0.0-44-generic`). The `reorder_10_bad` SerialCompat batch resumed after container interruptions. Only completed trials enter the tables.

## Evidence

| Benchmark | Ten-trial archive |
| --- | --- |
| `reorder_3_bad` and `reorder_4_bad` | [Raw logs and per-trial summaries](rq2-reorder3-4-ten-trials.TiDBkI.tar.gz) |
| `reorder_5_bad` | [Raw logs, Native results, build log, and restart record](rq2-reorder5-ten-trials.nffwvi.tar.gz) |
| `reorder_10_bad` | [Raw logs, Native results, build log, and resume log](rq2-reorder10-ten-trials.1TfDzW.tar.gz) |

### Earlier three-trial comparisons

The earlier PERIOD-versus-Native batches are archived separately from the ten-trial results. In those batches, PERIOD detected the target assertion failure in 3/3 trials on each benchmark, first at schedule 6 for `reorder_3_bad` and schedule 9 for `reorder_4_bad`. Native recorded 0/3 detecting trials on each benchmark.

- [`reorder_3_bad` three-trial logs](rq2-reorder3-results.GlycQJ.tar.gz)
- [`reorder_4_bad` three-trial logs](rq2-results.XT5SKx.tar.gz)
