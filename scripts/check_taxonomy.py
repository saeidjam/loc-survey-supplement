import sys
from itertools import combinations

from common import DATA, MECHS, PROPS, Checker, read_csv


def main():
    c = Checker("Taxonomy ending conditions and property distinctness")
    rows = read_csv(DATA / "case_rows.csv")
    dec = {r["row_id"]: r for r in read_csv(DATA / "case_decisions.csv")}
    mech = {r["row_id"]: frozenset(r["mechanisms"].split(";")) for r in rows}

    # Objective ending conditions
    unknown = {m for s in mech.values() for m in s} - set(MECHS)
    c.check("Only mechanisms M1-M7 are used", not unknown, ",".join(sorted(unknown)))
    c.check("Every row is classified by >= 1 mechanism", all(mech.values()))
    for m in MECHS:
        n = sum(m in s for s in mech.values())
        c.check(f"{m} classifies at least one case", n > 0, f"{n} rows")
    vectors = {m: tuple(m in mech[r] for r in sorted(mech)) for m in MECHS}
    dup = [(a, b) for a, b in combinations(MECHS, 2) if vectors[a] == vectors[b]]
    c.check("No two mechanisms share an identical case assignment", not dup, str(dup))
    patterns = set(mech.values())
    c.check("20 rows yield 13 distinct mechanism patterns", len(rows) == 20 and len(patterns) == 13,
            f"{len(rows)} rows, {len(patterns)} patterns")

    # Property distinctness
    viol = {r: {p for p in PROPS if dec[r][p] == "V"} for r in dec}
    for p in PROPS:
        c.check(f"Property {p} is violated in at least one row (non-vacuous)", any(p in v for v in viol.values()))
    for a, b in combinations("FOA", 2):
        ab = any(a in v and b not in v for v in viol.values())
        ba = any(b in v and a not in v for v in viol.values())
        c.check(f"{a} and {b} separate empirically (each violated without the other)", ab and ba)
    alone = {p: sum(v == {p} for v in viol.values()) for p in PROPS}
    c.check("Sole violated property: F in 3 rows, O in 2, A in 6",
            (alone["F"], alone["O"], alone["A"]) == (3, 2, 6), str(alone))
    i_rows = [r for r, v in viol.items() if "I" in v]
    c.check("I separates from F and A", all("F" not in viol[r] and "A" not in viol[r] for r in i_rows))
    print(f"  note: I co-occurs with O in its only violation row(s) {i_rows}; "
          "I/O separation rests on the definition, not on an observed case.")
    return c.close()


if __name__ == "__main__":
    sys.exit(main())
