"""Build every local module, audit the proof dependencies, and index named results."""
from __future__ import annotations
import argparse
import hashlib
import pathlib
import re
import subprocess

ROOT = pathlib.Path(__file__).resolve().parents[1]
WORK = ROOT / "lean"
LOG = ROOT / "tmp" / "lean"
LOG.mkdir(parents=True, exist_ok=True)


def run(*args, log):
    r = subprocess.run(args, cwd=WORK, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    (LOG / log).write_bytes(r.stdout)
    data = r.stdout.decode("utf-8", "replace")
    if r.returncode or re.search(r"^(?:warning|error):", data, re.M):
        raise RuntimeError("\n".join(x for x in data.splitlines() if not x.startswith("trace:"))[-4000:])
    return data


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="refresh the source and axiom index")
    args = parser.parse_args()
    sources = sorted((WORK / "ATGNotes").rglob("*.lean")) + [WORK / "ATGNotes.lean"]
    named = {}
    modules = set()
    for path in sources:
        mod = ".".join(path.relative_to(WORK).with_suffix("").parts)
        modules.add(mod)
        source = path.read_text(encoding="utf-8")
        sha = hashlib.sha256(source.encode()).hexdigest()
        for no, line in enumerate(source.splitlines(), 1):
            if re.search(r"\b(sorry|admit|native_decide)\b|^\s*(private\s+)?axiom\b", line):
                raise ValueError(f"{mod}:{no}: incomplete or unaudited proof")
            m = re.match(r"^(?:@\[[^]]+\]\s+)?(?:theorem|lemma)\s+([^\s(:{]+)", line)
            if m:
                name = f"{mod}.{m[1]}"
                if name in named:
                    raise ValueError(f"duplicate name: {name}")
                named[name] = f"{mod}\t{no}\t{m[1]}\t{sha}"
    run("lake", "build", "ATGNotes", log="build.txt")
    result = run("lake", "env", "lean", "../checks/Audit.lean", log="audit.txt")
    loaded = set(re.findall(r"^MODULE (\S+)", result, re.M))
    if loaded != modules:
        raise RuntimeError(f"unaccounted modules: {loaded ^ modules}")
    passed = dict(re.findall(r"^PASS (\S+) #\[(.*)\]", result, re.M))
    missing = set(named).difference(passed)
    if missing or not named:
        raise RuntimeError(f"missing declarations: {missing}")
    index = "module\tline\ttheorem\tsource_sha256\taxioms\n"
    index += "".join(f"{row}\t{passed[name] or '[]'}\n" for name, row in named.items())
    dest = ROOT / "docs" / "lean-index.tsv"
    if args.write:
        dest.write_text(index, encoding="utf-8", newline="\n")
    elif dest.read_text(encoding="utf-8") != index:
        raise RuntimeError("Index no longer matches proofs. Review and use --write to refresh.")
    print(f"{len(modules)-1} lecture modules + root; {len(named)} named results; "
          f"{len(passed)} theorem declarations including generated auxiliaries.")
    print("Axiom allowlist: propext, Classical.choice, Quot.sound.")


if __name__ == "__main__":
    main()
