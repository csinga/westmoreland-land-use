"""Development across Westmoreland."""

from collections import Counter, defaultdict
from math import isfinite


def cells(data, *names):
    """Yield row, column and aligned values. Null values are preserved."""
    layers = [data[name] for name in names]
    rows = len(layers[0])
    cols = len(layers[0][0]) if rows else 0
    if not cols or any(len(a) != rows or any(len(r) != cols for r in a) for a in layers):
        raise ValueError("Expected nonempty rectangular grids of equal size")
    for r in range(rows):
        for c in range(cols):
            yield r, c, tuple(a[r][c] for a in layers)


def hectares(data):
    size = data["cell_m"]
    if not isfinite(size) or size <= 0:
        raise ValueError("Provide the positive cell width in metres")
    return size ** 2 / 10000


def analyze(data):
    unit = hectares(data)
    weights = data["weights"]
    if any(not 0 <= w <= 1 for w in weights.values()):
        raise ValueError("Fractions must be between zero and one")
    zones = defaultdict(Counter)
    for _,_,(z,k) in cells(data,"zones","cover"):
        if None not in (z,k):
            zones[z][k] += 1
    out = {}
    for z, counts in zones.items():
        total = sum(counts.values())
        built = sum(v for k,v in counts.items() if k in weights)
        sealed = sum(v*weights.get(k,0) for k,v in counts.items())
        out[z] = dict(area_ha=total*unit, developed_pct=round(100*built/total,2),
                      impervious_ha=round(sealed*unit,5), impervious_pct=round(100*sealed/total,2),
                      cover_ha={k:n*unit for k,n in counts.items()})
    return out

def main():
    import argparse
    import json
    from pathlib import Path

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, nargs="?", default=Path(__file__).with_name("example.json"))
    parser.add_argument("-o", "--output", type=Path)
    args = parser.parse_args()
    try:
        payload = json.loads(args.input.read_text(encoding="utf-8"))
        report = analyze(payload)
        output = json.dumps(report, ensure_ascii=False, indent=2, allow_nan=False)
        if args.output:
            args.output.write_text(output + "\n", encoding="utf-8")
        else:
            print(output)
    except (ValueError, KeyError, TypeError, OSError, IndexError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
