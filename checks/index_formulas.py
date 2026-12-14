"""Index every numbered equation by label, printed page and source line.
Run after build_pdf.py. The interpretation of the entries is in docs/equation-map.md.
"""
from __future__ import annotations
import argparse
import re
from pathlib import Path
from collections import Counter

ROOT = Path(__file__).resolve().parents[1]


def locations(name, seen):
    path = ROOT / (name + ".tex")
    if path in seen:
        raise ValueError(f"duplicate input {name}")
    seen.add(path)
    data = path.read_text(encoding="utf-8")
    for no, line in enumerate(data.splitlines(), 1):
        line = re.split(r"(?<!\\)%", line)[0]
        for op, arg in re.findall(r"\\(label|input)\{([^{}]+)\}", line):
            if op == "input":
                yield from locations(arg.removesuffix(".tex"), seen)
            else:
                yield arg, (path.relative_to(ROOT).as_posix(), no)


def index(job, write):
    aux = (ROOT / f"tmp/pdfs/{job}.aux").read_text(encoding="utf-8")
    numbers = {k: (n, p) for k, n, p in re.findall(
        r"\\newlabel\{([^}]+)\}\{\{([^{}]*)\}\{([^{}]+)\}", aux)}
    labels = list(locations(job, set()))
    by_name = dict(labels)
    if len(labels) != len(by_name):
        raise ValueError("repeated labels")
    rows = []
    for name, (path, line) in labels:
        if name.split(":")[0] not in {"eq", "thm", "prop", "in", "lem", "ex", "def", "cor"}:
            continue
        num, page = numbers[name]
        rows.append((name, num, page, path, line))
    partitions = Counter(r[0].split(":")[0] for r in rows)
    equations = [r[1] for r in rows if r[0].startswith("eq:")]
    if len(equations) != len(set(equations)):
        raise ValueError("Two equation labels refer to the same number.")
    by_chapter = {}
    for n in equations:
        part, k = n.rsplit(".", 1)
        by_chapter.setdefault(part, set()).add(int(k))
    for part, nums in by_chapter.items():
        expected = set(range(1, max(nums)+1))
        if nums != expected:
            raise ValueError(f"Missing equation labels in chapter {part}: {expected - nums}")
    tsv = "label\tnumber\tprinted_page\tfile\tline\n"
    tsv += "".join("\t".join(map(str, row)) + "\n" for row in rows)
    dest = ROOT / f"docs/{job}-formulas.tsv"
    if write:
        dest.write_text(tsv, encoding="utf-8", newline="\n")
    elif dest.read_text(encoding="utf-8") != tsv:
        raise RuntimeError(f"Index for {job} needs review. Use --write to refresh.")
    print(f"{job}: {dict(partitions)}")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("jobs", nargs="+", choices=["book", "studies", "lecture"])
    p.add_argument("--write", action="store_true")
    args = p.parse_args()
    for job in args.jobs:
        index(job, args.write)
