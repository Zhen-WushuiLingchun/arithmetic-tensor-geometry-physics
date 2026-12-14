"""Run XeLaTeX from the project root and refuse to publish a broken build."""
from __future__ import annotations
import argparse
from pathlib import Path
import re
import shutil
import subprocess

ROOT = Path(__file__).resolve().parents[1]
TARGETS = {"lecture": "lecture.tex", "book": "book.tex", "blueprint": "plan/blueprint.tex", "studies": "studies.tex"}
BAD = ("Overfull", "Missing character", "There were undefined references",
       "There were undefined citations", "There were multiply-defined labels",
       "Label(s) may have changed", "LaTeX Font Warning:", "destination with the same identifier",
       "Token not allowed in a PDF string", "Rerun to get", "LaTeX Error:")

def build(job, publish=True):
    out = ROOT / "tmp/pdfs"
    out.mkdir(parents=True, exist_ok=True)
    tex = TARGETS[job]
    previous = None
    for turn in range(1, 6):
        cmd = ["xelatex", "-disable-installer", "-no-shell-escape", "-interaction=nonstopmode",
               "-halt-on-error", "-file-line-error", "-output-directory=tmp/pdfs", tex]
        proc = subprocess.run(cmd, cwd=ROOT, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        (out / (job + ".stdout")).write_bytes(proc.stdout)
        if proc.returncode:
            raise RuntimeError(proc.stdout.decode("utf8", "replace")[-2500:])
        log = (out / f"{job}.log").read_text(encoding="utf8", errors="replace")
        state = [(out / f"{job}.{e}").read_bytes() for e in ("aux", "toc", "out") if (out / f"{job}.{e}").exists()]
        if state == previous and not re.search(r"Rerun to get|Label\(s\) may have changed", log):
            break
        previous = state
    else:
        raise RuntimeError("References did not stabilize")
    errors = [l for l in log.splitlines() if any(s in l for s in BAD)]
    if errors:
        raise RuntimeError("\n".join(errors))
    file = out / f"{job}.pdf"
    if publish:
        public = ROOT / "output/pdf"
        public.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(file, public / file.name)
    print(f"{job}   {turn} XeLaTeX passes   {file.stat().st_size} bytes   references stable")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("jobs", nargs="*", default=list(TARGETS))
    parser.add_argument("--preview", action="store_true", help="Leave PDFs in tmp/pdfs")
    args = parser.parse_args()
    for target in args.jobs:
        build(target, not args.preview)
