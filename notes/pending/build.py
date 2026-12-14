"""Typeset the separate review copy, without adding a target to the lecture."""
from pathlib import Path
import argparse
import shutil
import sys

import fitz

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "checks"))
import build_pdf
from verify_print import links


def inspect(f):
    with fitz.open(f) as doc:
        markers = "未经独立复核的研究候选"
        names = doc.resolve_names()
        assert all(1 <= x[2] <= len(doc) for x in doc.get_toc())
        sections = [t[2] for t in doc.get_toc() if t[0] == 1]
        assert sections
        out = [doc.get_toc(), names]
        for i, p in enumerate(doc, start=1):
            s = p.get_text().strip()
            assert s and "??" not in s and "\ufffd" not in s, i
            if i == 1 or i >= sections[0]:
                assert markers in "".join(s.split()), i
            for w in p.get_text("words"):
                assert 30 <= w[0] < w[2] <= p.rect.width-30, (i, w)
                assert 0 <= w[1] <= w[3] <= p.rect.height, (i, w)
            out.append((s, links(doc, p), p.get_pixmap(dpi=72).digest))
        print(f"{f.parent.name}: {len(doc)} pages, {len(sections)} parts, "
              f"{sum(len(x[1]) for x in out[2:])} links.")
        return out


def main():
    if not __debug__:
        raise RuntimeError("run without -O")
    parser = argparse.ArgumentParser(description=__doc__)
    g = parser.add_mutually_exclusive_group()
    g.add_argument("--preview", action="store_true")
    g.add_argument("--verify", action="store_true")
    opts = parser.parse_args()
    build_pdf.TARGETS["research"] = "notes/pending/research.tex"
    build_pdf.build("research", publish=False)
    preview = ROOT / "tmp/pdfs/research.pdf"
    delivery = HERE / "research.pdf"
    p = inspect(preview)
    if opts.preview:
        return
    if not opts.verify:
        shutil.copyfile(preview, delivery)
    assert p == inspect(delivery), "Different text, links or rendering."


if __name__ == "__main__":
    main()
