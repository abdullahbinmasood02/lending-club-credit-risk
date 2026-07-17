"""Chunked, memory-efficient risk pipeline for the LendingClub book.

Designed for the real 2.26M-row / 1.6 GB accepted-loans CSV:
- reads in 250k-row chunks, keeping 13 of 151 columns
- dtype diet: float32 + categoricals (>2.5 GB naive -> <400 MB)
- builds grade/purpose/DTI risk ladders and expected-loss shares

Run on the demo sample:      python src/make_sample.py && python src/pipeline.py
Run on the real Kaggle file: python src/pipeline.py path/to/accepted_2007_2018.csv
"""
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
GREEN, RED = "#16a34a", "#c2604e"

KEEP = ["loan_amnt", "term", "int_rate", "grade", "sub_grade", "emp_length",
        "home_ownership", "annual_inc", "verification_status", "purpose",
        "dti", "loan_status", "issue_d"]
DTYPES = {"loan_amnt": "float32", "annual_inc": "float32", "dti": "float32",
          "grade": "category", "sub_grade": "category", "purpose": "category",
          "home_ownership": "category", "verification_status": "category",
          "term": "category", "loan_status": "category", "emp_length": "category"}

def load(path: Path) -> pd.DataFrame:
    chunks = pd.read_csv(path, usecols=lambda c: c in KEEP, dtype=DTYPES,
                         chunksize=250_000, low_memory=True)
    df = pd.concat(chunks, ignore_index=True)
    df["int_rate"] = (df["int_rate"].astype(str).str.strip().str.rstrip("%")
                        .replace("nan", None).astype("float32"))
    mb = df.memory_usage(deep=True).sum() / 1e6
    print(f"loaded {len(df):,} loans at {mb:.0f} MB in memory")
    return df

def ladder(resolved: pd.DataFrame, col: str, min_n: int = 500) -> pd.DataFrame:
    g = (resolved.groupby(col, observed=True)
         .agg(loans=("charged_off", "size"),
              default_rate=("charged_off", "mean"),
              avg_loan=("loan_amnt", "mean"),
              avg_rate=("int_rate", "mean")))
    g = g[g["loans"] >= min_n]
    g["exp_loss_share_pct"] = (g["loans"] * g["avg_loan"] * g["default_rate"])
    g["exp_loss_share_pct"] = (100 * g["exp_loss_share_pct"]
                               / g["exp_loss_share_pct"].sum()).round(1)
    g["default_rate"] = (g["default_rate"] * 100).round(1)
    g[["avg_loan", "avg_rate"]] = g[["avg_loan", "avg_rate"]].round(1)
    return g.sort_values("default_rate", ascending=False)

def main() -> None:
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "data" / "sample_loans.csv"
    df = load(path)
    resolved = df[df["loan_status"].isin(["Fully Paid", "Charged Off"])].copy()
    resolved["charged_off"] = (resolved["loan_status"] == "Charged Off").astype("int8")
    resolved["dti_band"] = pd.qcut(resolved["dti"], 5,
                                   labels=["very low", "low", "mid", "high", "very high"])

    lines = [f"# Results ({path.name})\n",
             f"Loans: **{len(df):,}** | resolved: **{len(resolved):,}** | "
             f"charge-off rate: **{resolved.charged_off.mean():.1%}**\n"]
    for col in ["grade", "purpose", "dti_band", "term", "verification_status"]:
        t = ladder(resolved, col)
        lines += [f"## Default ladder: {col}\n", t.to_markdown(), ""]

    g = ladder(resolved, "grade").sort_index()
    fig, ax = plt.subplots(figsize=(8, 4))
    ax.bar(g.index.astype(str), g["default_rate"], color=GREEN)
    ax.set_title("Charge-off rate by grade", fontsize=12, fontweight="bold", loc="left")
    ax.set_ylabel("% charged off")
    for i, v in enumerate(g["default_rate"]):
        ax.text(i, v + 0.4, f"{v:.1f}", ha="center", fontsize=9)
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout(); fig.savefig(ROOT / "charts" / "grade_ladder.png", dpi=150)

    (ROOT / "results" / "results.md").write_text("\n".join(lines), encoding="utf-8")
    print("ladders written to results/results.md")

if __name__ == "__main__":
    main()
