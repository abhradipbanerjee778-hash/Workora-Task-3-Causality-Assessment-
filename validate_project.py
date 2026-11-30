from pathlib import Path
import pandas as pd

root = Path(__file__).parent
cases = pd.read_csv(root / "source_causality_cases.csv")
questions = pd.read_csv(root / "source_naranjo_questions.csv")
register = pd.read_csv(root / "naranjo_causality_register.csv")

assert len(cases) == 20, f"Expected 20 cases, found {len(cases)}"
assert len(questions) == 10, f"Expected 10 Naranjo questions, found {len(questions)}"
assert cases["CaseID"].is_unique
assert set(register["CaseID"]) == set(cases["CaseID"])

for _, row in register.iterrows():
    score = sum(int(row[f"Q{i} score"]) for i in range(1, 11))
    assert score == int(row["Naranjo total"]), f"Score mismatch for {row['CaseID']}"
    total = score
    expected = "Definite" if total >= 9 else "Probable" if total >= 5 else "Possible" if total >= 1 else "Unlikely"
    assert expected == row["Causality category"], f"Category mismatch for {row['CaseID']}"

print("PASS: 20 cases, 10 questions, unique case IDs, all totals and category bands validated.")
print("This is structural validation only; it does not validate clinical causality.")
