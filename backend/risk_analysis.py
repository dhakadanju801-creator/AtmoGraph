import pandas as pd
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

DATA_PATH = ROOT / "data/processed/cleaned_supply_chain.csv"
OUTPUT_PATH = ROOT / "outputs/supply_chain_risk_analysis.csv"


def classify_risk(row):
    score = 0

    if row["disruption_severity"] >= 4:
        score += 2
    elif row["disruption_severity"] >= 3:
        score += 1

    if row["production_impact_pct"] >= 50:
        score += 2
    elif row["production_impact_pct"] >= 25:
        score += 1

    if row["revenue_loss_usd"] >= 100000:
        score += 2
    elif row["revenue_loss_usd"] >= 50000:
        score += 1

    if row["has_backup_supplier"] == 0:
        score += 1

    if score >= 5:
        return "High Risk"
    elif score >= 3:
        return "Medium Risk"
    else:
        return "Low Risk"


def main():
    print("\n===== ATMOGRAPH RISK ANALYSIS =====")

    df = pd.read_csv(DATA_PATH)

    required_columns = [
        "disruption_severity",
        "production_impact_pct",
        "revenue_loss_usd",
        "has_backup_supplier"
    ]

    df = df.dropna(subset=required_columns)

    df["risk_level"] = df.apply(classify_risk, axis=1)

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUTPUT_PATH, index=False)

    print("\n===== RISK ANALYSIS COMPLETE =====")
    print("\nRisk Distribution:")
    print(df["risk_level"].value_counts())

    print("\nSaved:", OUTPUT_PATH)


if __name__ == "__main__":
    main()