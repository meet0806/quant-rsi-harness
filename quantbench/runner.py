"""Local, trusted adapters only. A temporary working directory is not a sandbox."""

from hashlib import sha256
import json
from pathlib import Path
import random
import subprocess
from tempfile import TemporaryDirectory
from time import monotonic

from .cases import VERSION, cases, digest


def write_json(path: Path, obj):
    with path.open("x", encoding="utf-8") as stream:
        json.dump(obj, stream, indent=2, allow_nan=False)
        stream.write("\n")


def export(target):
    target.mkdir(parents=True, exist_ok=False)
    for case_id, task in cases().items():
        write_json(target / f"{case_id}.json", task)


def run(target, command, timeout, seed, case_id=None):
    if not command or timeout < 1:
        raise ValueError("provide an adapter command and a positive timeout")
    tasks = cases()
    order = [case_id] if case_id else list(tasks)
    random.Random(seed).shuffle(order)
    target.mkdir(parents=True, exist_ok=False)
    failures = 0
    with (target / "attempts.jsonl").open("x", encoding="utf-8") as ledger:
        for task_id in order:
            task = tasks[task_id]
            status = "ok"
            response = b""
            with TemporaryDirectory() as work:
                start = monotonic()
                try:
                    proc = subprocess.run(
                        command, cwd=work, input=json.dumps(task).encode(),
                        stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
                        timeout=timeout, check=False,
                        creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0),
                    )
                except subprocess.TimeoutExpired:
                    status = "timeout"
                else:
                    if proc.returncode:
                        status = f"exit_{proc.returncode}"
                    elif len(proc.stdout) > 65536:
                        status = "oversized"
                    else:
                        response = proc.stdout
                elapsed = monotonic() - start
            if status == "ok":
                (target / f"{task_id}.json").write_bytes(response)
            else:
                failures += 1
            record = {
                "version": VERSION, "case_id": task_id, "task_sha256": digest(task),
                "response_sha256": sha256(response).hexdigest() if status == "ok" else None,
                "order_seed": seed, "timeout_s": timeout,
                "elapsed_s": round(elapsed, 6), "status": status,
            }
            ledger.write(json.dumps(record) + "\n")
            ledger.flush()
    return failures
