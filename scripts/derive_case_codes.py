import sys
from collections import Counter

from common import DATA, PROPS, Checker, read_csv


def derive(assessed, violation, attempt):
    if violation:
        return "V"
    if attempt:
        return "T"
    if assessed:
        return "N"
    return "NE"


def main():
    c = Checker("Case codes re-derived from evidence flags")
    flags = read_csv(DATA / "case_evidence_flags.csv")
    published = {r["row_id"]: r for r in read_csv(DATA / "case_decisions.csv")}
    rows = read_csv(DATA / "case_rows.csv")

    derived = {}
    for f in flags:
        a, v, t = (int(f[k]) for k in ("assessed", "violation_established", "attempt_documented"))
        if (v or t) and not a:
            c.check(f"{f['row_id']}/{f['property']}: flags consistent", False, "violation/attempt without assessment")
        derived[(f["row_id"], f["property"])] = derive(a, v, t)

    mismatches = [(r, p, derived[(r, p)], published[r][p])
                  for r in published for p in PROPS if derived[(r, p)] != published[r][p]]
    c.check("All 80 derived codes equal the published codes", not mismatches, f"{len(mismatches)} mismatches")
    for m in mismatches:
        print("     mismatch:", m)

    counts = Counter(published[r][p] for r in published for p in PROPS)
    c.check("20 coded rows", len(published) == 20)
    c.check("18 distinct cases", len({r["case_id"] for r in rows}) == 18)
    c.check("80 decisions", sum(counts.values()) == 80)
    for code, exp in (("NE", 56), ("V", 17), ("T", 3), ("N", 4)):
        c.check(f"{code} = {exp}", counts[code] == exp, f"observed {counts[code]}")
    c.check("Post-freeze rows: 12 cases", len({r["case_id"] for r in rows if r["coded_after_freeze"] == "1"}) == 12)

    print("\n  Property-level summary (V/T/N/NE):")
    for p in PROPS:
        pc = Counter(published[r][p] for r in published)
        print(f"    {p}: " + "  ".join(f"{k}={pc[k]}" for k in ("V", "T", "N", "NE")))
    return c.close()


if __name__ == "__main__":
    sys.exit(main())
