# Fresh-container validation

Jiao Yuhan (1240023651) ran these checks on 5 December 2026 using fresh PERIOD containers on an Ubuntu 22.04.5 VirtualBox guest. The guest used Linux `6.8.0-149-generic` and Docker `29.1.3`. The pinned artifact contained Ubuntu 18.04.5, Clang 10.0.0, Python 3.6.9, and upstream PERIOD commit `b6f72a7b06d01ffa7114b640312873ec2578a5ea`. The raw details and the exact image digest are in `environment.log` and `vm-and-image.log` in the [validation archive](rq123-clean-container-validation.tar.gz).

| Check | Representative workload | Observed result | Files under `logs/` in the archive |
| --- | --- | --- | --- |
| RQ1 schedule exploration | `reorder_4_bad` | PERIOD explored 100 schedules with 13 error interleavings. SerialCompat explored 384 schedules with 84 error interleavings. Both recorded zero timeouts. | `build-retry.log`, `period.log`, `serialcompat.log` |
| RQ2 Native execution | `reorder_4_bad` | All 100 attempts in the saved CSV exited normally within the five-second limit. The controlled runs used the same workload as the RQ1 check. | `rq2-native-check.csv`, `rq2-native-check.log`, `period.log`, `serialcompat.log` |
| RQ3 Ubuntu timing | `reorder_5_bad` | Native and PERIOD each recorded ten completed timings with exit status zero. | `rq3-build.log`, `rq3-timing-check.csv`, `rq3-period-check-retry.log`, `rq3-timing.patch` |

These are representative checks. The formal runs and results remain in the [RQ1](../WSL2/RQ1/README.md), [RQ2](../RQ2/README.md), and [RQ3](../RQ3/README.md) result sets. The RQ3 check covers the Ubuntu Native/PERIOD path. The separate SCTBench comparators remain documented with their Linux Mint measurement archives.

## Repeat the checks

Run [Step 1 of the quick start](../../README.md#step-1-controlled-scheduling-on-reorder_4_bad) to build and run the RQ1 workload. From the same checkout and Ubuntu terminal, use the pinned `image` value from the quick start and start another fresh container for the remaining checks:

```bash
mkdir -p reproduction-output/rq2-rq3
sudo docker run --rm --privileged \
  --mount "type=bind,src=$PWD,dst=/replication,readonly" \
  --mount "type=bind,src=$PWD/reproduction-output/rq2-rq3,dst=/results" \
  "$image" bash /replication/scripts/validate-rq2-rq3.sh
```

The [script](../../scripts/validate-rq2-rq3.sh) puts the compiled Native executable in the container and saves its attempt number and exit status. It applies the recorded timing patch to a separate PERIOD runner beside the original so the runner can import its companion modules. `rq3-timing-check.csv` reports wall-clock time from process launch through collection of the process output. Expect 100 Native attempts for RQ2 and ten rows per mode for RQ3. The observed times and failure counts can vary with the environment.

The archive preserves two failed setup attempts for context. `build.log` records the initial build from a partial source tree. `rq3-period-check.log` records the attempt to run the timing script from `/tmp`. Use the corresponding `*-retry.log` files for the successful runs.

## README walkthrough on 6 December 2026

Jiao Yuhan ran both Quick Start steps from a fresh checkout of commit `37d97d3` using the pinned PERIOD image. The VM could not connect directly to GitHub, so the checkout was created from a Git bundle and its commit was verified before running.

- RQ1: PERIOD completed 100 schedules with 12 error interleavings. SerialCompat completed 384 schedules with 79 error interleavings. Both recorded zero timeouts.
- RQ2: All 100 Native attempts exited with status 0.
- RQ3: Native and PERIOD each recorded ten completed timings with exit status 0.

[Download the build, environment, and run logs](readme-validation-37d97d3.tar.gz).
