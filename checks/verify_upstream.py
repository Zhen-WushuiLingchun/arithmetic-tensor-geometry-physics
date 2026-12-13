"""Read-only verification of the cited snapshot of openai/math."""
from __future__ import annotations
import argparse
import hashlib
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SHA = "0a7d702ba75db81ba09de7600adeefcd637588c1"
DIRS = [
    "Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026",
    *[s + "-December-11-2026" for s in [
        "Arithmetic-tensor-geometry",
        "Adelic-comparison-for-tensors-and-Hodge-filtrations",
        "Monodromy-and-algebraic-relations-among-periods",
        "Algebraic-independence-of-odd-zeta-values",
        "Schanuels-conjecture",
        "The-p-adic-Schanuel-conjecture",
        "The-conjectures-of-Leopoldt-and-Gross-Kuzmin",
        "The-Mumford-Tate-conjecture-for-abelian-varieties",
    ]],
]
OTHER = [
    "README.md", "history.md", "lean/lean-toolchain", "lean/docs/382.md",
    "lean/OAI/NumberTheory/Transcendence/CurvePeriods/ApproximationAndSubspace.lean",
    *["lean/ComparatorChallenges/" + s + ".lean" for s in [
        "HoffmanBasis", "ZagierMZV", "CurvePeriodSubspace",
        "CurvePeriodApproximation", "PiPolynomialApproximation", "RiemannZetaValues"]],
]


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--write", action="store_true", help="refresh local hash list for the pinned commit")
    ap.add_argument("--source", type=Path, default=ROOT.parent / "openai-math")
    args = ap.parse_args()
    src = args.source.resolve()

    def git(*argv):
        return subprocess.check_output(["git", "--no-optional-locks", "-C", str(src), *argv])

    if git("rev-parse", "HEAD").decode().strip() != SHA:
        raise ValueError(f"Expected openai/math at {SHA}")
    paths = list(OTHER)
    for d in DIRS:
        base = f"preprints/{d}/"
        paths += [base+"paper.pdf"]
        tex = [n for n in git("ls-tree", "-r", "--name-only", "HEAD", "--", base).decode().splitlines()
               if n.endswith(".tex")]
        if not tex:
            raise ValueError(f"No TeX files under {base}")
        paths.extend(tex)
    rows = ["sha256\tfile"]
    for name in paths:
        data = (src / name).read_bytes()
        if not name.endswith(".pdf"):
            data = data.replace(b"\r\n", b"\n")
        rows.append(hashlib.sha256(data).hexdigest() + "\t" + name)
    dat = "\n".join(rows) + "\n"
    target = ROOT / "references/upstream.tsv"
    if args.write:
        if git("status", "--porcelain", "--untracked-files=no", "--", *paths):
            raise RuntimeError("Changes in the upstream working tree")
        target.write_text(dat, encoding="utf-8", newline="\n")
    elif dat != target.read_text(encoding="utf-8"):
        raise RuntimeError("Source hash mismatch")
    print(f"{SHA}: {len(paths)} source files, {len(DIRS)} papers. Text hashes normalize CRLF.")


if __name__ == "__main__":
    main()
