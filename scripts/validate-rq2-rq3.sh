#!/usr/bin/env bash
# Run inside the pinned PERIOD container with /replication and /results mounted.
set -euo pipefail
ulimit -c 0

export ROOT_DIR="${ROOT_DIR:-/workdir/PERIOD}"
commit=b6f72a7b06d01ffa7114b640312873ec2578a5ea
test "$(git -C "$ROOT_DIR" rev-parse HEAD)" = "$commit"
git -C "$ROOT_DIR" checkout "$commit" -- evaluation/CS/reorder_4 evaluation/CS/reorder_5

cd "$ROOT_DIR/evaluation/CS/reorder_4"
clang -g -O0 -pthread reorder_4_bad.c -o /tmp/reorder_4_native
printf 'attempt,exit_code\n' > /results/rq2-native-check.csv
: > /results/rq2-native-check.log
for i in $(seq 1 100); do
    status=0
    timeout 5s /tmp/reorder_4_native >> /results/rq2-native-check.log 2>&1 || status=$?
    printf '%s,%s\n' "$i" "$status" >> /results/rq2-native-check.csv
done

cd "$ROOT_DIR/evaluation/CS/reorder_5"
bash ./build.sh 2>&1 | tee /results/rq3-build.log
test -x ./reorder_5_bad
clang -g -O0 -pthread reorder_5_bad.c -o ./reorder_5_bad_native

dbds="$ROOT_DIR/tool/DBDS"
timed_runner="$dbds/run_PDS_timed_check.py"
archive=/replication/formal-results/validation/rq123-clean-container-validation.tar.gz
tar -xOzf "$archive" logs/rq3-timing.patch | patch --batch -o "$timed_runner" "$dbds/run_PDS.py"

python3 - <<'PY'
import csv
import subprocess
import time

command = [
    "sudo", "Dry_Run=0", "DBDS_Run=1",
    "ASAN_OPTIONS=abort_on_error=1:detect_leaks=0",
    "TSAN_OPTIONS=report_bugs=1", "./reorder_5_bad_native",
]
with open("/results/rq3-timing-check.csv", "w", newline="") as output:
    writer = csv.writer(output)
    writer.writerow(["mode", "elapsed_ms", "outcome", "exit_code"])
    for _ in range(10):
        started = time.perf_counter()
        child = subprocess.Popen(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        try:
            child.communicate(timeout=5)
            outcome = "completed"
        except subprocess.TimeoutExpired:
            child.kill()
            child.communicate()
            outcome = "timeout"
        elapsed_ms = (time.perf_counter() - started) * 1000
        writer.writerow(["native", "%.3f" % elapsed_ms, outcome,
                         child.returncode if outcome == "completed" else ""])
PY

python3 -u "$timed_runner" -y -d 3 -t 5 -f 10 ./reorder_5_bad \
    2>&1 | tee /results/rq3-period-check.log
cut -d, -f1,3,4 /results/rq3-timing-check.csv | sort | uniq -c
