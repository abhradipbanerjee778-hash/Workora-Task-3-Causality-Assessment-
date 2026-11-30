# Methodology and scoring rules

## 1. Scoring source
The project uses the 10 questions and exact score columns in the supplied `source_naranjo_questions.csv`. The answer selected for each question is multiplied by the corresponding supplied score; the ten scores are summed.

## 2. Score categories
Conventional Naranjo bands used:
| Total | Category |
|---:|---|
| ≥9 | Definite |
| 5–8 | Probable |
| 1–4 | Possible |
| ≤0 | Unlikely |

## 3. Evidence mapping
| Naranjo question | Case-pack evidence rule |
|---|---|
| Q1 Previous conclusive reports? | Unknown: no literature evidence supplied |
| Q2 Event after drug administered? | Yes: onset is after treatment initiation |
| Q3 Improved on withdrawal/antagonist? | Positive dechallenge = Yes; negative = No; unknown = Unknown |
| Q4 Reappeared on re-administration? | Positive rechallenge = Yes; negative = No; not done/unknown = Unknown |
| Q5 Alternative causes? | Unknown: cannot infer exclusion from indication or concomitant medicine list |
| Q6 Placebo reappearance? | Unknown: no placebo information |
| Q7 Toxic drug level? | Unknown: no drug level |
| Q8 Dose-response? | Unknown: no dose-response data |
| Q9 Similar previous reaction? | Unknown: no prior reaction history |
| Q10 Objective evidence? | Unknown: no objective confirmation supplied |

## 4. Interpretation cautions
- Unknown answers score 0 according to the supplied score key.
- A temporal association is necessary but does not establish causality.
- Dechallenge/rechallenge are transcribed from the case pack and not independently verified.
- A positive rechallenge may materially increase a score; the lack of supporting clinical details must be considered when interpreting the result.
- Do not infer causation from case frequency.
- Keep severity distinct from regulatory seriousness; this task scores causality, not seriousness.
- All records are fictional and for education only.
