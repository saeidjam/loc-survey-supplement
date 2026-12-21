import argparse
import math
import sys
from collections import Counter

from common import CODES, DATA, PROPS, read_csv


def cohen_kappa(a, b, labels=CODES):
    n = len(a)
    po = sum(x == y for x, y in zip(a, b)) / n
    ca, cb = Counter(a), Counter(b)
    pe = sum(ca[l] * cb[l] for l in labels) / (n * n)
    if pe == 1:
        return po, float("nan"), float("nan")
    k = (po - pe) / (1 - pe)
    se = math.sqrt(po * (1 - po) / (n * (1 - pe) ** 2))
    return po, k, se


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--second", default=str(DATA / "blind_recoding_sheet.csv"))
    args = ap.parse_args()

    first = {r["row_id"]: r for r in read_csv(DATA / "case_decisions.csv")}
    second = {r["row_id"]: r for r in read_csv(args.second)}
    print("\n== Inter-rater agreement ==")
    filled = [(r, p) for r in first for p in PROPS if second.get(r, {}).get(p, "").strip()]
    if not filled:
        print("  Blind recoding sheet not yet completed: no agreement computed.")
        return 0
    bad = [(r, p, second[r][p]) for r, p in filled if second[r][p].strip() not in CODES]
    if bad:
        print("  Invalid codes in second-coder file:", bad)
        return 1
    a = [first[r][p] for r, p in filled]
    b = [second[r][p].strip() for r, p in filled]
    po, k, se = cohen_kappa(a, b)
    print(f"  decisions compared: {len(filled)} of 80")
    print(f"  percent agreement:  {100*po:.1f}%")
    print(f"  Cohen's kappa:      {k:.3f}  (95% CI {max(-1, k-1.96*se):.3f} to {min(1, k+1.96*se):.3f})")
    for p in PROPS:
        pa = [first[r][p] for r, q in filled if q == p]
        pb = [second[r][p].strip() for r, q in filled if q == p]
        if pa:
            po_p, k_p, _ = cohen_kappa(pa, pb)
            print(f"    {p}: agreement {100*po_p:.1f}%, kappa {k_p:.3f} (n={len(pa)})")
    print("  confusion (rows coder 1, cols coder 2):")
    print("        " + "".join(f"{l:>5}" for l in CODES))
    for l1 in CODES:
        print(f"    {l1:>3} " + "".join(f"{sum(x==l1 and y==l2 for x,y in zip(a,b)):>5}" for l2 in CODES))
    disagreements = [(r, p, first[r][p], second[r][p]) for r, p in filled if first[r][p] != second[r][p].strip()]
    for d in disagreements:
        print("    disagreement:", d)
    return 0


if __name__ == "__main__":
    sys.exit(main())
