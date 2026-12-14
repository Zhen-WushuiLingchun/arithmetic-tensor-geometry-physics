"""Rebuild and verify the local lecture. Run at the repository root.

The normal run reproduces the book, numerical examples, equation index
and local Lean audit. It needs no upstream checkout or network after
the local dependencies have been installed. --upstream also compares
the fixed source hashes. --research additionally runs seven separate
checks that are not evidence for new statements in the lecture.
"""
from __future__ import annotations

import argparse
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
LOG = ROOT / "tmp/verify"
CHAPTERS = ("foundations", "relay", "crossing", "collinear", "codes", "walk",
            "period_match", "moments", "channels", "chiral", "modular", "hexagon",
            "sunrise", "mathieu")
RESEARCH = ("border", "impurity", "resolution", "angular", "weighted",
            "sunset_orbit", "wkb_pairs")


def stages(args):
    if not args.examples_only:
        yield "build_pdf", "book", "studies", "blueprint", "lecture", "--preview"
        yield "index_formulas", "book", "studies", "lecture"
        yield "verify_print",
    for name in CHAPTERS:
        yield "check_" + name,
    if not args.examples_only:
        yield "check_lean",
    if args.upstream:
        yield "verify_upstream",
    if args.research:
        for name in RESEARCH:
            yield ("check_" + name, "8") if name == "wkb_pairs" else ("check_" + name,)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--research", action="store_true", help="also test pending notes")
    p.add_argument("--upstream", action="store_true", help="check the pinned sibling clone")
    p.add_argument("--examples-only", action="store_true", help="skip XeLaTeX and Lean")
    args = p.parse_args()
    LOG.mkdir(parents=True, exist_ok=True)
    expected = {"check_" + n for n in (*CHAPTERS, *RESEARCH, "lean")}
    files = {f.stem for f in (ROOT / "checks").glob("check_*.py")}
    if files != expected:
        raise RuntimeError(f"Review the list of example checks: {sorted(files ^ expected)}")
    failed = []
    jobs = list(stages(args))
    for job in jobs:
        name, *params = job
        cmd = [sys.executable, "-I", "-X", "utf8", f"checks/{name}.py", *params]
        proc = subprocess.run(cmd, cwd=ROOT, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        (LOG / (name + ".txt")).write_bytes(proc.stdout)
        if proc.returncode:
            failed.append(name)
            print("FAIL", name, flush=True)
            print(proc.stdout.decode("utf-8", errors="replace")[-1500:], flush=True)
        else:
            print("PASS", name, flush=True)
    if failed:
        raise SystemExit("Failed: " + ", ".join(failed))
    print(f"All {len(jobs)} checks passed. Logs in tmp/verify/.")


if __name__ == "__main__":
    main()
