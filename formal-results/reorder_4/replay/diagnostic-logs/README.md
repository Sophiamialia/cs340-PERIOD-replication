# Reorder 4 Replay and Compatibility Diagnostic Logs

## 1. Purpose

This directory stores supplementary replay and compatibility
diagnostic logs collected during the reorder_4_bad experiments.

These logs are retained for traceability and debugging.
They are not counted as additional formal experimental trials.

## 2. Reproduction Logs

The `reproduce-*.log` files record attempts to replay selected
error schedules from different PERIOD output directories.

The observed results include:

- Schedules 47 and 80: assertion failures were reproduced.
- Schedule 222: no assertion failure was observed in the
  recorded attempts.
- Schedule 349: no assertion failure was observed in the
  recorded attempts.

A zero process exit code alone does not establish that an
assertion failure was reproduced. The output must also be
examined for the corresponding assertion failure message.

Some logs have identical SHA256 hashes. They are retained
as originally collected rather than silently deleted.

## 3. Shared-Memory Fix Smoke Logs

The `shmfix-*.log` files record supplementary smoke tests.

| Method | Error Interleavings | Timeout Interleavings | Elapsed Time (s) |
|---|---:|---:|---:|
| PERIOD | 12 | 0 | 2.38919 |
| SerialCompat | 90 | 0 | 10.24238 |
| SerialCompat (second run) | 90 | 0 | 10.92163 |

These are diagnostic smoke-test results, not formal repeated
benchmark measurements. The two SerialCompat runs are retained
separately because their log contents differ.

## 4. Related Smoke Tests

The separate `../smoke-tests/` directory contains three
schedule replay logs:

- Schedule 47: assertion failure observed.
- Schedule 80: assertion failure observed.
- Schedule 222: no assertion failure observed.

## 5. Integrity Verification

`SHA256SUMS` records the SHA256 hashes of the archived log files.

Verify the files with:

```bash
sha256sum -c SHA256SUMS
```

## 6. Limitations

These records document selected diagnostic attempts.
They do not establish exhaustive replay coverage or replace
the formal experimental results.
