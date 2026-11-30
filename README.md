# Workora Pharmacovigilance Internship – Task 3
## Causality Assessment using the Naranjo Algorithm

### Objective
Assess the relationship between a suspected drug and an adverse reaction using the supplied 10-question Naranjo framework, calculate the score, assign a causality category, and document a case-specific clinical rationale.

### Source materials supplied
- `source_causality_cases.csv` – 20 fictional case narratives and case fields (SYN-PV-011 to SYN-PV-030).
- `source_naranjo_questions.csv` – exact 10 questions and Yes / No / Unknown score key.
- `source_README.txt` – synthetic-data handling instructions.

### Deliverables
- `Naranjo_Causality_Scoring_Workbook.xlsx` – summary register, individual case worksheets, original cases and scoring key.
- `Naranjo_Causality_Justification_Report.pdf` – case-by-case 10-question worksheets, totals, classifications and clinical rationale.
- `naranjo_causality_register.csv` – machine-readable summary with each question's answer and score.
- `methodology_and_scoring.md` – scoring rules and limitations.
- `validate_project.py` – reproducible structural and score validation.
- Original source files retained unchanged.

### Causality score interpretation
Using conventional Naranjo category bands:
- 9 or more: Definite
- 5–8: Probable
- 1–4: Possible
- 0 or less: Unlikely

### Important scoring decisions
- The exact score values in the supplied `naranjo_questions.csv` are used.
- Q2 is Yes because the reported reaction occurred after drug administration.
- Q3 follows the supplied Dechallenge field: Positive = Yes; Negative = No; Unknown = Unknown.
- Q4 follows the supplied Rechallenge field: Positive = Yes; Negative = No; Not done / Unknown = Unknown.
- Q1 and Q5–Q10 are Unknown because the source cases do not provide evidence needed to answer them. Unknown scores 0 under the supplied key.
- “None reported” for concomitant medicines does not prove that alternative causes were excluded.
- No prior literature, drug labels, external clinical data, placebo exposure, serum drug levels, dose-response data, prior similar reaction, or objective test results are invented.

### Limitations and responsible interpretation
The dataset contains brief fictional narratives. It does not provide detailed event dates, dose changes, rechallenge details, investigations, differential diagnoses, medical history, or independently verifiable supporting documents. A positive rechallenge field is scored as reported but is not independently validated. Scores are educational classifications, not proof of causation or a substitute for clinical judgement.

### Suggested GitHub repository description
`Educational Naranjo causality assessment of 20 fictional pharmacovigilance cases, including scored worksheets, clinical rationales and an Excel case register.`

### Suggested GitHub topics
`pharmacovigilance` `Naranjo-Algorithm` `causality-assessment` `ADR` `drug-safety` `clinical-pharmacy` `synthetic-data`
