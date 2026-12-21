import sys
from collections import Counter

from common import DATA, SEARCH, Checker, read_csv

STAGE1_SEED = 77
REPORTED_CORPUS = 113


def main():
    c = Checker("Search logs and corpus size")
    s2 = read_csv(SEARCH / "stage2_queries.csv")
    s3 = read_csv(SEARCH / "stage3_procedures.csv")

    for r in s2:
        parts = sum(int(r[k]) for k in ("duplicate", "excluded", "already_retained", "new"))
        c.check(f"Stage 2 {r['query_id']}: D+E+R+N = results kept", parts == int(r["results_kept"]))
    t2 = {k: sum(int(r[k]) for r in s2) for k in ("results_kept", "duplicate", "excluded", "already_retained", "new")}
    c.check("Stage 2 totals 40/7/8/5/20",
            (t2["results_kept"], t2["duplicate"], t2["excluded"], t2["already_retained"], t2["new"]) == (40, 7, 8, 5, 20),
            str(t2))
    c.check("Stage 2 unique records = 33", t2["results_kept"] - t2["duplicate"] == 33)

    for r in s3:
        parts = sum(int(r[k]) for k in ("duplicate", "already_retained", "new", "excluded"))
        c.check(f"Stage 3 {r['procedure_id']}: D+R+N+E = records", parts == int(r["records"]))
        crit = sum(int(x.split(":")[1]) for x in r["exclusion_criteria"].split(";") if x.strip())
        c.check(f"Stage 3 {r['procedure_id']}: exclusion criteria sum to E", crit == int(r["excluded"]))
    t3 = {k: sum(int(r[k]) for r in s3) for k in ("records", "duplicate", "already_retained", "new", "excluded")}
    c.check("Stage 3 totals 62/18/8/16/20",
            tuple(t3.values()) == (62, 18, 8, 16, 20), str(t3))
    after2 = STAGE1_SEED + t2["new"]
    c.check("Corpus after Stage 2 = 97", after2 == 97, str(after2))
    c.check("Corpus after Stage 3 = 113", after2 + t3["new"] == REPORTED_CORPUS, str(after2 + t3["new"]))

    # Per-record logs: only checked once filled in
    for stage, summary, key in (("2", s2, "query_id"), ("3", s3, "procedure_id")):
        recs = read_csv(SEARCH / f"stage{stage}_records.csv")
        if not recs:
            print(f"  note: search/stage{stage}_records.csv has no records yet; per-record checks skipped")
            continue
        for s in summary:
            sub = [r for r in recs if r["query_or_procedure_id"] == s[key]]
            disp = Counter(r["disposition"] for r in sub)
            exp_n = int(s.get("results_kept") or s.get("records"))
            c.check(f"Stage {stage} {s[key]}: per-record log has {exp_n} rows", len(sub) == exp_n, str(dict(disp)))

    ev = read_csv(DATA / "evidence_dataset.csv")
    roles = Counter(r["role"] for r in ev)
    c.check(f"Corpus records in evidence_dataset.csv = reported {REPORTED_CORPUS}",
            roles["corpus"] == REPORTED_CORPUS, f"observed {dict(roles)}")
    uncited = [r["key"] for r in ev if r["cited_in_sections"] == "(not cited)"]
    c.check("Every bibliography entry is cited in the manuscript", not uncited, ",".join(uncited))
    return c.close()


if __name__ == "__main__":
    sys.exit(main())
