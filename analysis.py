"""Pandas/NumPy analysis and Matplotlib visualisations."""
from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from storage import COMPLAINTS_FILE

OUT_DIR = Path(__file__).parent / "outputs"

def run_analysis():
    OUT_DIR.mkdir(exist_ok=True)
    df = pd.read_csv(COMPLAINTS_FILE)

    # Data cleaning: standardise text, handle missing values and remove duplicates.
    df = df.drop_duplicates(subset=["complaint_id"])
    text_cols = ["category", "priority", "block", "status"]
    for col in text_cols:
        df[col] = df[col].fillna("Unknown").astype(str).str.strip().str.title()
    df["created_on"] = pd.to_datetime(df["created_on"], errors="coerce")
    df["resolved_on"] = pd.to_datetime(df["resolved_on"], errors="coerce")
    df["days_to_resolve"] = (df["resolved_on"] - df["created_on"]).dt.days
    df["days_to_resolve"] = df["days_to_resolve"].clip(lower=0)

    # Filtering and grouping.
    open_cases = df[df["status"].str.lower() != "resolved"]
    by_category = df.groupby("category").size().sort_values(ascending=False)
    by_block = df.groupby("block").size().sort_values(ascending=False)
    resolved = df[df["days_to_resolve"].notna()]
    monthly = df.set_index("created_on").resample("MS").size()
    unique_categories = {str(x) for x in df["category"].dropna().tolist()}

    # NumPy statistics.
    durations = resolved["days_to_resolve"].dropna().to_numpy(dtype=float)
    avg_days = float(np.mean(durations)) if len(durations) else 0.0
    std_days = float(np.std(durations)) if len(durations) else 0.0
    median_days = float(np.median(durations)) if len(durations) else 0.0

    # Chart 1: complaint count by category.
    plt.figure(figsize=(8, 4.5))
    by_category.plot(kind="bar")
    plt.title("Complaints by Category"); plt.xlabel("Category"); plt.ylabel("Number")
    plt.tight_layout(); plt.savefig(OUT_DIR / "complaints_by_category.png"); plt.close()

    # Chart 2: monthly complaint trend.
    plt.figure(figsize=(8, 4.5))
    monthly.plot(kind="line", marker="o")
    plt.title("Monthly Complaint Trend"); plt.xlabel("Month"); plt.ylabel("Complaints")
    plt.tight_layout(); plt.savefig(OUT_DIR / "monthly_trend.png"); plt.close()

    # Chart 3: complaints by hostel block.
    plt.figure(figsize=(6, 6))
    by_block.plot(kind="pie", autopct="%1.1f%%", ylabel="")
    plt.title("Complaints by Block")
    plt.tight_layout(); plt.savefig(OUT_DIR / "complaints_by_block.png"); plt.close()

    # Extra chart 4: resolution duration histogram.
    plt.figure(figsize=(8, 4.5))
    if len(durations):
        plt.hist(durations, bins=min(10, max(3, len(durations))))
    plt.title("Complaint Resolution Time"); plt.xlabel("Days"); plt.ylabel("Frequency")
    plt.tight_layout(); plt.savefig(OUT_DIR / "resolution_time.png"); plt.close()

    top_category = str(by_category.index[0]) if len(by_category) else "N/A"
    top_block = str(by_block.index[0]) if len(by_block) else "N/A"
    summary = (
        "HOSTEL COMPLAINT ANALYTICS - INSIGHTS SUMMARY\n"
        "============================================\n"
        f"Total complaints analysed: {len(df)}\n"
        f"Open / in-progress complaints: {len(open_cases)}\n"
        f"Unique complaint categories (set): {len(unique_categories)}\n"
        f"Most reported category: {top_category}\n"
        f"Block with most complaints: {top_block}\n"
        f"Average resolution time: {avg_days:.2f} days\n"
        f"Median resolution time: {median_days:.2f} days\n"
        f"Resolution-time standard deviation (NumPy): {std_days:.2f} days\n"
        "\nInterpretation: Use the category and block charts to identify where\n"
        "maintenance attention is most needed. Review open cases regularly and\n"
        "prioritise urgent complaints to improve hostel services.\n"
    )
    (OUT_DIR / "insights_summary.txt").write_text(summary, encoding="utf-8")
    return summary
