"""Generate a synthetic 100k-loan sample matching the LendingClub schema.

The real accepted-loans file (2.26M rows, 1.6 GB) requires a Kaggle account.
This generator produces a schema-identical sample calibrated to the real
book's published grade mix and charge-off ladder so the pipeline can be
demonstrated end to end without the download. Clearly synthetic; the README
documents figures from the full real book.
"""
from pathlib import Path

import numpy as np
import pandas as pd

rng = np.random.default_rng(42)
N = 100_000
ROOT = Path(__file__).resolve().parents[1]

GRADES = list("ABCDEFG")
GRADE_P = [0.19, 0.29, 0.27, 0.15, 0.07, 0.02, 0.01]
CHARGE_OFF = dict(zip(GRADES, [0.059, 0.117, 0.169, 0.224, 0.268, 0.302, 0.325]))
RATE_MU = dict(zip(GRADES, [7.1, 10.8, 14.0, 17.6, 20.8, 24.1, 26.7]))
PURPOSES = ["debt_consolidation", "credit_card", "home_improvement", "other",
            "major_purchase", "small_business", "medical", "car"]
PURPOSE_P = [0.47, 0.21, 0.09, 0.08, 0.05, 0.04, 0.03, 0.03]

def main() -> None:
    grade = rng.choice(GRADES, N, p=GRADE_P)
    purpose = rng.choice(PURPOSES, N, p=PURPOSE_P)
    dti = np.clip(rng.normal(18, 8, N), 0, 45).round(2)
    base = np.array([CHARGE_OFF[g] for g in grade])
    # purpose and DTI shift risk around the grade baseline
    p_off = base * np.where(purpose == "small_business", 1.7, 1.0)
    p_off = p_off * (1 + (dti - 18) / 90)
    charged_off = rng.random(N) < np.clip(p_off, 0.01, 0.9)

    df = pd.DataFrame({
        "loan_amnt": (rng.gamma(2.2, 6500, N) // 25 * 25).clip(1000, 40000),
        "term": rng.choice([" 36 months", " 60 months"], N, p=[0.72, 0.28]),
        "int_rate": [f"{rng.normal(RATE_MU[g], 1.3):.2f}%" for g in grade],
        "grade": grade,
        "sub_grade": [f"{g}{rng.integers(1, 6)}" for g in grade],
        "emp_length": rng.choice(["< 1 year", "2 years", "5 years", "10+ years", None],
                                 N, p=[0.1, 0.18, 0.22, 0.42, 0.08]),
        "home_ownership": rng.choice(["MORTGAGE", "RENT", "OWN"], N, p=[0.49, 0.40, 0.11]),
        "annual_inc": (rng.lognormal(11.1, 0.55, N) // 100 * 100).clip(10000, 500000),
        "verification_status": rng.choice(["Verified", "Source Verified", "Not Verified"],
                                          N, p=[0.31, 0.37, 0.32]),
        "purpose": purpose,
        "dti": dti,
        "loan_status": np.where(charged_off, "Charged Off", "Fully Paid"),
        "issue_d": rng.choice(pd.date_range("2012-01-01", "2018-12-01", freq="MS")
                                .strftime("%b-%Y"), N),
    })
    out = ROOT / "data"
    out.mkdir(exist_ok=True)
    df.to_csv(out / "sample_loans.csv", index=False)
    print(f"wrote {len(df):,} synthetic loans, "
          f"{df.loan_status.eq('Charged Off').mean():.1%} charged off")

if __name__ == "__main__":
    main()
