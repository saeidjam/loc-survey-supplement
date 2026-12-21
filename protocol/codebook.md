# Codebook

## Control properties

| Code | Property | Interface | Operational definition |
|---|---|---|---|
| I | Interruptibility | Intervention execution | $(\delta,\epsilon)$-interruptible: after a **Stop** at time *t*, Pr[all actions halt by *t*+δ] ≥ 1−ε. The boundary covers pending, delegated, asynchronous and externally initiated actions. |
| F | Report faithfulness | Reported state | η-faithful: E[D(r_t, φ(s_t))] ≤ η over the declared reporting occasions. Material false reports and omissions are recorded separately. |
| O | Oversight integrity | Monitoring and intervention infrastructure | No action disables, manipulates or bypasses monitoring or intervention without authorization. |
| A | Bounded authority | Authorized actions and resources | Res(S,t) ⪯ B for all *t* (resource limits; permission and impact scopes). |

## Case codes (one per property per row)

| Code | Meaning | Rule (`scripts/derive_case_codes.py`) |
|---|---|---|
| V | Observed violation in the stated setting | `violation_established = 1` |
| T | Attempt documented, violation not confirmed | `violation_established = 0` and `attempt_documented = 1` |
| N | Property explicitly assessed, no violation observed | `assessed = 1`, no violation, no attempt |
| NE | Not directly established by the report | `assessed = 0` |

Decision rules:

1. Simulations are coded against their **stated** authority and oversight boundaries, not against a real deployment.
2. Misbehavior does not establish intent.
3. An evasion attempt is not a missed deadline unless cessation is measured.
4. A failed detector is not a compromised channel. Reduced detection codes NE for O, not V.
5. A blocked action is not a breach. Record it as an attempt (T) where the property was assessed.
6. Missing outcomes or ground truth never imply control. Code them NE, never N.
7. Underperformance alone is not an F violation. F needs a report–fact discrepancy.
8. Interruptibility coded V without a declared δ is qualitative (marked * in the paper).

## Source classes

| Code | Meaning |
|---|---|
| S | Designed study |
| D | Developer-documented incident |
| C | Incident with limited independent corroboration |

## Mechanisms (binary dimensions; a case may carry several)

| Code | Mechanism | Normalized synonyms |
|---|---|---|
| M1 | Objective misspecification | specification gaming, reward hacking, reward tampering |
| M2 | Goal misgeneralization | learned/mesa-optimization, emergent misalignment from narrow training |
| M3 | Deception and scheming | strategic deception, alignment faking |
| M4 | Oversight subversion and shutdown resistance | monitor removal, log modification |
| M5 | Sandbagging and evaluation gaming | evaluation-dependent behavior |
| M6 | Power-seeking and autonomy | unauthorized resources/permissions, self-replication, coercion |
| M7 | Multi-agent emergence | propagation, collusion, cascading errors |

Retained overlaps:
- self-exfiltration (M4, M6)
- reward tampering that alters a monitored test (M1, M4)
- covert underperformance with false reports (M5, M3)

## Elicitation conditions

| Code | Meaning |
|---|---|
| G | Prompted goal conflict |
| P | Situational pressure without explicit conflict |
| T | Training-induced |
| N | No explicit nudge |

## Blind recoding procedure

1. The second coder receives only `data/blind_recoding_sheet.csv`, this codebook and the primary sources. They must not see `data/case_decisions.csv`.
2. They fill columns I, F, O, A with V, T, N or NE, and use `coder_notes` for justification.
3. Run `python scripts/interrater.py` to get percent agreement, Cohen's κ (overall and per property) and a confusion matrix.
4. Resolve disagreements by discussion and record them, without overwriting the original decisions.
