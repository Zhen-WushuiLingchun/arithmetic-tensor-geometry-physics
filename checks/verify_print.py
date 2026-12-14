"""Compare the current PDFs to a fresh preview and trace printed numerals.

Uses rendered pages, not a file hash (the PDF creation date can change).
Checks page targets, equation anchors and separately typed fallback references.
An external URL in a PDF is checked for its scheme, not for online availability.
"""
from __future__ import annotations

import csv
from pathlib import Path
import re

import fitz

ROOT = Path(__file__).resolve().parents[1]
PREVIEW = ROOT / "tmp/pdfs"
DELIVERY = ROOT / "output/pdf"


def read_index(job):
    with (ROOT / "docs" / f"{job}-formulas.tsv").open(encoding="utf-8") as inp:
        return {r["label"]: r for r in csv.DictReader(inp, delimiter="\t")}


def links(doc, page):
    out = []
    for link in page.get_links():
        kind = link["kind"]
        box = tuple(round(v, 3) for v in link["from"])
        if kind in (fitz.LINK_GOTO, fitz.LINK_NAMED):
            number = link["page"]
            assert 0 <= number < len(doc), (page.number + 1, link)
            out.append(("go", box, number, link.get("nameddest")))
        elif kind == fitz.LINK_URI:
            uri = link["uri"]
            if not uri.startswith(("https://", "http://")):
                raise ValueError(f"Unexpected URL at {page.number + 1}: {uri}")
            out.append(("web", box, uri))
        else:
            raise ValueError((page.number + 1, link))
    return out


def pages(job, idx):
    with fitz.open(PREVIEW / (job + ".pdf")) as fresh, fitz.open(DELIVERY / (job + ".pdf")) as doc:
        assert len(doc) == len(fresh) and doc.get_toc() == fresh.get_toc(), job
        assert all(1 <= t[2] <= len(doc) for t in doc.get_toc()), (job, "bad outline")
        targets = doc.resolve_names()
        assert targets == fresh.resolve_names(), (job, "destinations changed")
        eq = {"equation." + r["number"]: r["printed_page"]
              for k, r in idx.items() if k.startswith("eq:")}
        assert set(eq) == {v for v in targets if v.startswith("equation.")}, (job, "anchors")
        for dest, printed in eq.items():
            assert targets[dest]["page"] == targets["page." + printed]["page"], (job, dest)
        n = k = 0
        for i, (p, q) in enumerate(zip(doc, fresh, strict=True), start=1):
            text = p.get_text().strip()
            assert text and "??" not in text and "\ufffd" not in text, (job, i, "missing text")
            assert text == q.get_text().strip(), (job, i, "text differs")
            words = p.get_text("words")
            for w in words:
                if w[0] < 30 or w[2] > p.rect.width - 30 or w[1] < 0 or w[3] > p.rect.height:
                    raise ValueError((job, i, "text near the crop", w))
            plinks = links(doc, p)
            assert plinks == links(fresh, q), (job, i, "links differ")
            n += sum(1 for l in plinks if l[0] == "go")
            k += len(plinks)
            assert p.rect == q.rect and p.get_pixmap(dpi=72).digest == q.get_pixmap(dpi=72).digest, \
                (job, i, "rendering differs from delivery")
        print(f"{job}: {len(doc)} pages, {len(eq)} numbered equations, {n} internal links, "
              f"{k-n} web link rectangles; preview and delivery agree.")


def main():
    if not __debug__:
        raise RuntimeError("run without -O")
    first, later, full = (read_index(j) for j in ("book", "studies", "lecture"))
    assert not first.keys() & later.keys()
    merged = {**first, **later}
    assert full.keys() == merged.keys()
    for key, r in merged.items():
        assert all(r[col] == full[key][col] for col in ("number", "file", "line")), key
    count = 0
    aux = (PREVIEW / "book.aux").read_text(encoding="utf-8")
    labels = dict(re.findall(r"\\newlabel\{([^}]+)\}\{\{([^{}]*)\}", aux))
    for f in (ROOT / "chapters").rglob("*.tex"):
        for name, num in re.findall(r"\\fromfirst\{([^{}]+)\}\{([^{}]+)\}",
                                    f.read_text(encoding="utf-8")):
            assert labels[name] == num, (f, name, num, labels[name])
            count += 1
    print(f"Matched {len(merged)} labeled entries across editions and {count} fallback references.")
    for job, idx in (("book", first), ("studies", later), ("lecture", full), ("blueprint", {})):
        pages(job, idx)


if __name__ == "__main__":
    main()
