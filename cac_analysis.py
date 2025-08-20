"""
CAC Analysis - 2024 Quarterly Data
Generated with LLM assistance (Jules / ChatGPT Codex)
Author: 23f2004131@ds.study.iitm.ac.in
"""

import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

INDUSTRY_TARGET = 150.0

def load_data(csv_path: str) -> pd.DataFrame:
    df = pd.read_csv(csv_path)
    # Ensure correct types
    df['CAC'] = pd.to_numeric(df['CAC'], errors='coerce')
    return df

def compute_stats(df: pd.DataFrame) -> dict:
    avg = df['CAC'].mean()
    latest_quarter = df.iloc[-1]['Quarter']
    latest_cac = df.iloc[-1]['CAC']
    delta_vs_target = latest_cac - INDUSTRY_TARGET
    pct_above_target = (delta_vs_target / INDUSTRY_TARGET) * 100.0
    trend = (df['CAC'].iloc[-1] - df['CAC'].iloc[0]) / len(df.index)  # simple slope per step
    return {
        "average_cac": round(avg, 2),
        "latest_quarter": latest_quarter,
        "latest_cac": round(latest_cac, 2),
        "delta_vs_target": round(delta_vs_target, 2),
        "pct_above_target": round(pct_above_target, 2),
        "simple_slope_per_quarter": round(trend, 2),
    }

def plot_trend(df: pd.DataFrame, out_path: Path) -> None:
    plt.figure(figsize=(8, 5))
    x = list(range(len(df)))
    plt.plot(x, df['CAC'], marker='o', linewidth=2)
    plt.axhline(INDUSTRY_TARGET, linestyle='--')
    plt.xticks(x, df['Quarter'])
    plt.title('Customer Acquisition Cost (CAC) - 2024 Quarterly Trend')
    plt.xlabel('Quarter')
    plt.ylabel('CAC')
    plt.tight_layout()
    plt.savefig(out_path)
    plt.close()

def plot_gap(df: pd.DataFrame, out_path: Path) -> None:
    plt.figure(figsize=(8, 5))
    width = 0.35
    x = list(range(len(df)))
    # Bars for company CAC and target
    plt.bar([i - width/2 for i in x], df['CAC'], width=width, label='Company CAC')
    plt.bar([i + width/2 for i in x], [INDUSTRY_TARGET]*len(df), width=width, label='Industry Target (150)')
    plt.xticks(x, df['Quarter'])
    plt.title('CAC vs Industry Target')
    plt.xlabel('Quarter')
    plt.ylabel('CAC')
    plt.legend()
    plt.tight_layout()
    plt.savefig(out_path)
    plt.close()

if __name__ == "__main__":
    base = Path(__file__).resolve().parents[1]
    df = load_data(base / "data" / "cac_2024.csv")
    stats = compute_stats(df)
    (base / "charts").mkdir(parents=True, exist_ok=True)
    plot_trend(df, base / "charts" / "cac_trend.png")
    plot_gap(df, base / "charts" / "cac_vs_benchmark.png")
    # Save stats JSON for README/reference
    import json
    with open(base / "charts" / "stats.json", "w") as f:
        json.dump(stats, f, indent=2)
    print(json.dumps(stats, indent=2))