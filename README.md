# Reproducibility Package

**Is Losing Control of AI a Near-Term Risk? A Critical Survey of Control Failures, Systemic Risks, and Safeguards**

This repository contains the supplementary material described in the manuscript's *Reproducibility Package* subsection.

## Contents

| # | Item in the manuscript | Location |
|---|---|---|
| 1 | Protocol (questions, sources, stages, queries, eligibility, extraction form, appraisal criteria, ending conditions) | `protocol/protocol.md` |
| 2 | Per-record Stage 2–3 search logs with dispositions | `search/stage2_queries.csv`, `search/stage3_procedures.csv`, `search/stage2_records.csv`, `search/stage3_records.csv` |
| 3 | Shared evidence dataset (one record per corpus source) | `data/evidence_dataset.csv` |
| 4 | Codebook | `protocol/codebook.md` |
| 5 | All 80 case-level decisions, evidence summaries, mechanism assignments, blind recoding sheet | `data/case_rows.csv`, `data/case_decisions.csv`, `data/case_evidence_flags.csv`, `data/blind_recoding_sheet.csv` |
| 6 | Scripts | `scripts/` |

### Scripts

| Script | What it does |
|---|---|
| `reproduce_numbers.py` | Recomputes every numerical value in the paper: premise products, relay and Fréchet bounds, the beta-factor table (closed form **and** exact enumeration of all 2¹¹ outcomes in rational arithmetic), layered-defense product, spectral radii and branching totals, rare-event probability, rule of three and Wilson interval. |
| `derive_case_codes.py` | Re-derives the 80 V/T/N/NE codes from evidence flags and checks the reported totals (56 NE, 17 V, 3 T, 4 N). |
| `test_coding_rules.py` | Runs the 20 implementation checks of the coding rule (16 synthetic combinations plus 4 missing-observation cases). |
| `check_taxonomy.py` | Checks the objective ending conditions, the 13 distinct mechanism patterns, and property distinctness (F/O/A separation; sole-violation counts 3/2/6). |
| `check_search_and_corpus.py` | Checks the arithmetic of the Stage 2 and Stage 3 tables, the per-record logs, and the corpus size. |
| `interrater.py` | Computes percent agreement and Cohen's κ (overall, per property, confusion matrix) once the blind recoding sheet is completed. |
| `run_all.py` | Runs everything. Exits non-zero if any check fails. |

## Requirements and usage

Python ≥ 3.8, standard library only (nothing to install).

```bash
python scripts/run_all.py
```

or run any single script, for example `python scripts/reproduce_numbers.py`.

To compute inter-rater agreement:
1. Give a second coder `data/blind_recoding_sheet.csv` and `protocol/codebook.md`.
2. Ask them to fill columns I, F, O and A.
3. Run `python scripts/interrater.py` (or pass `--second path/to/file.csv`).

## Scope of the claims

- The scripts verify the arithmetic of the analytical models and the internal consistency of the coding. They do not validate the model parameters (which are illustrative) or real-world failure frequencies.
- The case matrix is illustrative and purposive, not a probability sample. NE codes reflect limited measurement coverage, not failure prevalence.
- All 80 decisions were made by one coder. Inter-rater reliability is reported only after the blind recoding is completed.

## Citation

See `CITATION.cff`. Please cite the paper when using this material.

## License

- Code (`scripts/`): MIT License (`LICENSE`).
- Data and documentation (`data/`, `search/`, `protocol/`): CC BY 4.0 (`LICENSE-DATA`).
- Bibliographic metadata describes third-party works, which remain under their owners' terms.
