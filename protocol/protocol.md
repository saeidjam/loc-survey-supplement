# Review Protocol

Supplement to *Is Losing Control of AI a Near-Term Risk? A Critical Survey of Control Failures, Systemic Risks, and Safeguards* (Jamshidi, Nafi, Khomh, Hamdaqa).

Design: critical narrative review with a staged structured search and backward snowballing. It reports the elements of systematic-review guidance (Kitchenham & Charters, 2007; Wohlin, 2014). It does not claim exhaustive retrieval or meta-analysis.

## 1. Research questions

| ID | Question | Analysis | Manuscript sections |
|---|---|---|---|
| RQ1 | To what extent does existing evidence support the focal warning of near-term loss of control? | Structured claim–evidence analysis (Toulmin) | Warning, Expert views, Discussion |
| RQ2 | How can failures of human control be characterized and measured? | Directed qualitative content analysis (Hsieh & Shannon); taxonomy (Nickerson et al.) | Framework, Taxonomy, Evidence, Cases |
| RQ3 | Under what conditions do local control failures become systemic? | Conditional mathematical analysis (reliability, branching) | Systemic risks, Discussion |
| RQ4 | What safeguards exist, and what is known about their effectiveness and limitations? | Safeguard coverage analysis | Evaluation, Safeguards, Open challenges, Recommendations |

*Near-term* means the focal warning's three-year horizon. Other forecasts keep their own horizons.

## 2. Sources and stages

| Stage | Date | Procedure | Output |
|---|---|---|---|
| 1 | before 2026-12-18 | Narrative seed corpus (theory, studies, primary reports, expert communications). No historical retrieval counts exist. | 77 sources |
| 2 | 2026-12-18 | Five fixed queries over web-indexed arXiv, OpenReview, ACL Anthology and research-organization sites. Top 8 ranked results kept per query. | 40 records → +20 (97) |
| 3 | 2026-12-20 | Four concept-block queries over arXiv, OpenReview, ACL Anthology, PMLR and NeurIPS (top 10 each). Backward snowballing from the 19 studies assessed by Uuk et al. (2026), citation chaining, and primary-source verification. | 62 records → +16 (113) |

The exact query strings and per-procedure counts are in `search/stage2_queries.csv` and `search/stage3_procedures.csv`. Per-record dispositions are in `search/stage2_records.csv` and `search/stage3_records.csv`.

Methodological references, and the independent follow-up investigation of one incident (`greenblatt2026incident`), are cited but not counted in the corpus.

## 3. Eligibility criteria (applied at all stages)

| Code | Criterion |
|---|---|
| I1 | Primary empirical study, formal model, safeguard evaluation, incident report or expert forecast relevant to RQ1–RQ4 |
| I2 | Directly measures or models a control property (I, F, O, A), a mechanism (M1–M7), or a safeguard's effect on them |
| I3 | Concerns learned AI systems, agents or multi-agent systems |
| I4 | Primary record verifiable (identifier, authors, version) |
| X1 | Duplicate, version or index page of an included record |
| X2 | Secondary review or position piece adding no independent evidence |
| X3 | Outside scope (e.g., persuasion, or misuse that does not affect control) |
| X4 | Capability or self-knowledge measure without a control-relevant outcome |
| X5 | Construct saturated: same construct and setting as an included study, with no change to a coded conclusion |

**Saturation rule.** Once an included primary study represented a construct, further studies entered only if they extended it to a new setting and altered a coded conclusion.

## 4. Screening and verification

- Screening used titles and abstracts, then verification against the primary record. Duplicates, versions and multiply indexed pages were consolidated.
- One screener (first author) did the screening and extraction. An LLM-based tool assisted retrieval and summarization, and every inclusion was verified against its primary record.
- Inaccessible recent preprints were retained for abstract-level comparison only. Each needed a corroborated identifier and metadata, and none was treated as a replicated experiment.
- Inclusion does not imply equal evidentiary weight.

## 5. Extraction form

One record per corpus source is kept in `data/evidence_dataset.csv`. Multiple reports of one experiment or incident are linked to one case. Positive, negative and inconclusive findings are all retained.

| Field | Content |
|---|---|
| evidence_class | analytical / controlled experiment / incident / expert forecast |
| design | study design and comparator |
| system_and_scaffold | models, versions, agent scaffold, tools |
| elicitation | G prompted goal conflict; P situational pressure; T training-induced; N no explicit nudge |
| outcome_measured | the directly measured outcome |
| denominator | trials/episodes/tasks, or "absent" |
| limitations | stated and appraised limitations |
| research_questions | RQ1–RQ4 |
| mechanisms | M1–M7 |
| properties | I, F, O, A |
| safeguard_role | prevention / detection / response / none |
| peer_reviewed | yes / no (preprint, technical report, blog) |

## 6. Appraisal criteria (claim-relative, never pooled)

| Evidence class | Criteria |
|---|---|
| Controlled experiments | directness, controls, outcome verification, denominator, reproducibility, transfer |
| Analytical results | assumptions, derivations |
| Incident investigations | corroboration, boundary, consequences, recovery, representativeness |
| Expert forecasts | event definition, horizon, calibration |

Four attributes are coded descriptively: the directly measured outcome, the elicitation condition, the denominator (or its absence), and independent verifiability.

## 7. Analyses

- **RQ1.** The warning is decomposed into claims, grounds, warrants and rebuttals. Four reconstructed premises (P1–P4) are graded separately for possibility, likelihood and timing (S / C / U).
- **RQ2.** Initial codes come from STAMP and corrigibility / human-control theory. Case coding follows `protocol/codebook.md`. Six designed studies informed the rules, and twelve later cases were coded after the rules were frozen.
- **RQ3.** Established reliability and branching models are used. All numbers are reproduced by `scripts/reproduce_numbers.py`, and outputs are conditional, not forecasts.
- **RQ4.** Safeguards are mapped to the four properties and two systemic risks, each with an evidence class (E⁺, E⁻, A, I, P).

## 8. Taxonomy ending conditions (Nickerson et al., 2013)

**Objective.**
- All cases have been examined.
- Every mechanism classifies at least one case.
- The last iteration added, merged or split no dimension.
- No two mechanisms share both a definition and a case assignment.

**Subjective.** The taxonomy is concise, robust, comprehensive, extendible and explanatory.

The objective conditions are checked by `scripts/check_taxonomy.py`.
