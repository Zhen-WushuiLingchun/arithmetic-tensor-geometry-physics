"""Run the pinned FormalGen connection screen on local interface records."""

import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile


UPSTREAM = "https://github.com/lamm-mit/FormalGen"
REVISION = "84c9d2a565a9c4be022d13d3ca33522b044030e4"
Z3_VERSION = "5.1.0.0"
BENCHMARK = Path("benchmark/connection_screen.py")
RECORDS = Path("benchmark/interfaces")
BENCHMARK_HASH = "43de09f3e77250ec3f4f24d7b5197d90cc18d963d8ed00e7345bab0a7c641daf"
BUNDLED_HASHES = {
    "interfaces.json": "3fcab7848d71c1b33465159ca818e5fc790876b823d513128b6b6c0e172dd786",
    "models.json": "11362a2362743e628ee039573a4de5e3fbfeff9c92c8711fa1fdc8bb633525a9",
    "aliases.json": "ca3d163bab055381827226140568f3bef7eaac187cebd76878e0b63e9e442356",
}

# Use an isolated interpreter and run only the staged benchmark.
LAUNCH = """
from importlib.metadata import PackageNotFoundError, version
import runpy
import sys

expected = sys.argv[2]
try:
    installed = version('z3-solver')
except PackageNotFoundError:
    installed = 'missing'
if installed != expected:
    raise SystemExit(f'Expected z3-solver=={expected}, found {installed}. See references/formalgen.md.')
runpy.run_path(sys.argv[1], run_name='__main__')
"""


def digest(content):
    return hashlib.sha256(content).hexdigest()


def read_pinned(path, expected):
    content = path.read_bytes()
    if digest(content) != expected:
        raise ValueError(f"Unexpected bytes in {path}. Use checkout {REVISION} with core.autocrlf=false.")
    return content


def screen(checkout, inputs, python, timeout, full):
    script = read_pinned(checkout / BENCHMARK, BENCHMARK_HASH)
    if inputs is None:
        records = {
            name: read_pinned(checkout / RECORDS / name, expected)
            for name, expected in BUNDLED_HASHES.items()
        }
    else:
        records = {name: (inputs / name).read_bytes() for name in BUNDLED_HASHES}

    venv_python = checkout / ".venv" / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
    if python is None:
        python = venv_python if venv_python.is_file() else Path(sys.executable)
    # Keep the venv path as passed. Resolving a POSIX venv symlink drops the venv.
    python = python.absolute()

    with tempfile.TemporaryDirectory(prefix="formalgen-screen-") as temp:
        root = Path(temp)
        (root / RECORDS).mkdir(parents=True)
        (root / BENCHMARK).write_bytes(script)
        for name, content in records.items():
            (root / RECORDS / name).write_bytes(content)
        process = subprocess.run(
            [str(python), "-I", "-B", "-X", "utf8", "-c", LAUNCH, str(root / BENCHMARK), Z3_VERSION],
            cwd=root,
            capture_output=True,
            encoding="utf-8",
            errors="replace",
            timeout=timeout,
            check=False,
        )
        if process.returncode:
            detail = process.stderr.strip() or process.stdout.strip()
            raise ValueError(f"Upstream screen exited {process.returncode}: {detail[-2000:]}")
        result_dir = root / "results/connection_screen"
        results = {
            path.stem: json.loads(path.read_text(encoding="utf-8"))
            for path in sorted(result_dir.glob("*.json"))
        }

    report = {
        "upstream": {"repository": UPSTREAM, "revision": REVISION, "benchmark_sha256": BENCHMARK_HASH},
        "z3_solver_package_version": Z3_VERSION,
        "inputs": "bundled_example" if inputs is None else "project_records",
        "input_sha256": {name: digest(content) for name, content in records.items()},
        "tally": results["tally"],
        "joint_outcomes": results["screen"]["joint_type_complete_pairs"],
        "scope": results["screen"]["scope"],
    }
    if full:
        report["upstream_results"] = results
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    default_checkout = Path.home() / ".codex/tools/FormalGen"
    parser.add_argument("--checkout", type=Path, default=Path(os.environ.get("FORMALGEN_CHECKOUT", default_checkout)))
    parser.add_argument("--print-checkout", action="store_true", help="print the effective shared checkout path and exit")
    parser.add_argument("--inputs", type=Path, help="directory with interfaces.json, models.json and aliases.json")
    parser.add_argument("--python", type=Path, help="path to the Python interpreter containing the pinned Z3 package")
    parser.add_argument("--timeout", type=int, default=60, help="benchmark timeout in seconds (default: 60)")
    parser.add_argument("--full", action="store_true", help="include the upstream graph and per-pair evidence in JSON")
    args = parser.parse_args()
    args.checkout = args.checkout.expanduser().resolve()
    if args.print_checkout:
        print(args.checkout)
        return
    if args.timeout <= 0:
        parser.error("--timeout must be positive")
    try:
        report = screen(args.checkout, args.inputs, args.python, args.timeout, args.full)
    except subprocess.TimeoutExpired:
        parser.exit(1, f"FormalGen screen exceeded {args.timeout} seconds.\n")
    except (OSError, ValueError, KeyError) as error:
        parser.exit(1, f"FormalGen screen failed: {error}\n")
    print(json.dumps(report, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
