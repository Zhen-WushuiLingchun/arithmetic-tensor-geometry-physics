"""Generate the point lists for the separate review copy."""
from pathlib import Path
import argparse
import math
import sys
import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "checks"))


def geometry():
    from check_impurity import theoretical, contour
    colors = ("Rust", "Ink,dashed", "Sea")
    points = [[], [], []]
    dots = []
    for j in range(2, 199):
        m = j/200
        x, _, _, z, p, g = theoretical(1., 1., m)
        for series, val in zip(points, (p, g, z), strict=True):
            series.append(f"({m:.3f},{val:.7f})")
        if j % 20 == 0:
            t = math.pi**2*contour(1., 1., x)[-1]/2
            assert abs(t-z) < 1e-12
            dots.append(f"({m:.3f},{t:.7f})")
    out = []
    for color, row in zip(colors, points, strict=True):
        out.append(r"\draw[thick," + color + "] plot coordinates {")
        out.extend(" ".join(row[k:k+6]) for k in range(0, len(row), 6))
        out.append("};")
    for d in dots:
        out.append(r"\draw[Sea,fill=white] " + d + " circle (1.6pt);")
    return "\n".join(out) + "\n"


def peak():
    lines = []
    for N,style in [(8,"Rust"),(64,"Ink,dashed"),(4096,"Sea")]:
        j=np.arange(2,N+1,dtype=np.float64)
        scale=np.log(j)/(2*math.log(N)**1.5)
        factor=4*j/(1+j)**2
        row=[]
        for u in range(121):
            v=u/40
            y=np.prod(1-factor*np.sin(scale*v)**2)
            assert 0<=y<=1
            row.append(f"({v:.3f},{y:.7f})")
        lines.append(r"\draw[thick," + style + "] plot coordinates {")
        lines.extend(" ".join(row[k:k+6]) for k in range(0,len(row),6))
        lines.append("};")
    return "\n".join(lines)+"\n"


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--write", action="store_true")
    opts = p.parse_args()
    for name, generator in (("impurity-paths", geometry), ("weighted-paths", peak)):
        f = HERE / (name + ".tex")
        data = generator()
        if opts.write:
            f.write_text(data, encoding="utf-8", newline="\n")
        assert data == f.read_text(encoding="utf-8")
        print(f"{f.name}: {len(data)} bytes, matched")


if __name__ == "__main__":
    main()
