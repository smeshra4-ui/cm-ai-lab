"""
rfi_analysis.py
Analyzes rfi_log.csv to answer three questions:
  1. How many days do RFIs take to get answered, by discipline and by assignee?
  2. Which open RFIs are past due as of 2026-10-30 (the data export date)?
  3. How many RFIs were submitted each month?

Uses calendar days. Void RFIs are excluded from every measure.
"""

import pandas as pd
import matplotlib
matplotlib.use("Agg")  # non-interactive backend for saving charts
import matplotlib.pyplot as plt
import os

# Create outputs folder if it doesn't exist
os.makedirs("outputs", exist_ok=True)

# --- Load data ---
df = pd.read_csv("rfi_log.csv", parse_dates=["date_submitted", "date_required", "date_answered"])

# The "as of" date from README.md
AS_OF = pd.Timestamp("2026-10-30")

# Remove Void RFIs from all analysis
df = df[df["status"] != "Void"].copy()
total = len(df)
closed = len(df[df["status"] == "Closed"])
open_rfis = len(df[df["status"] == "Open"])
print(f"Total RFIs (excluding Void): {total}  |  Closed: {closed}  |  Open: {open_rfis}")

# --- Question 1: Days to answer, by discipline and by assignee ---
# Only closed RFIs have an answer date
closed_df = df[df["status"] == "Closed"].copy()

# Calculate days to answer (calendar days)
closed_df["days_to_answer"] = (closed_df["date_answered"] - closed_df["date_submitted"]).dt.days

# By discipline
by_discipline = closed_df.groupby("discipline")["days_to_answer"].agg(["mean", "median", "count"])
by_discipline.columns = ["avg_days", "median_days", "count"]
by_discipline = by_discipline.round(2).sort_values("avg_days", ascending=False)

print("\n" + "=" * 60)
print("QUESTION 1a: Average days to answer by DISCIPLINE")
print("=" * 60)
print(by_discipline.to_string())

# By assignee
by_assignee = closed_df.groupby("assigned_to")["days_to_answer"].agg(["mean", "median", "count"])
by_assignee.columns = ["avg_days", "median_days", "count"]
by_assignee = by_assignee.round(2).sort_values("avg_days", ascending=False)

print("\n" + "=" * 60)
print("QUESTION 1b: Average days to answer by ASSIGNED TO")
print("=" * 60)
print(by_assignee.to_string())

# Overall average
overall_avg = closed_df["days_to_answer"].mean()
print(f"\nOverall average days to answer: {overall_avg:.2f}")

# Save tables to CSV
by_discipline.to_csv("outputs/avg_days_by_discipline.csv")
by_assignee.to_csv("outputs/avg_days_by_assignee.csv")

# --- Bar chart: average days to answer by discipline ---
fig, ax = plt.subplots(figsize=(10, 6))
colors = ["#0F3460", "#00B4D8", "#2EC4B6", "#E94560", "#FF6B35", "#7209B7", "#1A1A2E"]
bars = ax.bar(by_discipline.index, by_discipline["avg_days"], color=colors[:len(by_discipline)])

# Add value labels on each bar
for bar in bars:
    height = bar.get_height()
    ax.text(bar.get_x() + bar.get_width() / 2., height + 0.2,
            f"{height:.1f}", ha="center", va="bottom", fontsize=11, fontweight="bold")

ax.set_xlabel("Discipline", fontsize=12)
ax.set_ylabel("Average Days to Answer", fontsize=12)
ax.set_title("Average Days to Answer RFIs by Discipline (Calendar Days, Void Excluded)", fontsize=13)
ax.tick_params(axis="x", rotation=30)
plt.tight_layout()
plt.savefig("outputs/avg_days_by_discipline.png", dpi=150)
print("\nChart saved to outputs/avg_days_by_discipline.png")

# --- Question 2: Past-due open RFIs as of 2026-10-30 ---
open_df = df[df["status"] == "Open"].copy()
open_df["days_overdue"] = (AS_OF - open_df["date_required"]).dt.days
past_due = open_df[open_df["days_overdue"] > 0].sort_values("days_overdue", ascending=False)

print("\n" + "=" * 60)
print(f"QUESTION 2: Past-due open RFIs as of {AS_OF.date()}")
print("=" * 60)
print(f"Open RFIs: {len(open_df)}  |  Past due: {len(past_due)}")
if not past_due.empty:
    print("\nPast-due RFIs (oldest first):")
    display_cols = ["rfi_id", "date_submitted", "discipline", "subject", "assigned_to", "date_required", "days_overdue"]
    print(past_due[display_cols].to_string(index=False))
    past_due[display_cols].to_csv("outputs/past_due_rfis.csv", index=False)
    print("\nSaved to outputs/past_due_rfis.csv")

# --- Question 3: RFIs submitted each month ---
df["month"] = df["date_submitted"].dt.to_period("M")
monthly = df.groupby("month").size().reset_index(name="count")
monthly["month"] = monthly["month"].astype(str)

print("\n" + "=" * 60)
print("QUESTION 3: RFIs submitted per month")
print("=" * 60)
print(monthly.to_string(index=False))
monthly.to_csv("outputs/rfis_per_month.csv", index=False)

# Monthly bar chart
fig2, ax2 = plt.subplots(figsize=(12, 5))
ax2.bar(monthly["month"], monthly["count"], color="#0F3460")
ax2.set_xlabel("Month", fontsize=12)
ax2.set_ylabel("RFIs Submitted", fontsize=12)
ax2.set_title("RFIs Submitted per Month (Void Excluded)", fontsize=13)
ax2.tick_params(axis="x", rotation=45)
plt.tight_layout()
plt.savefig("outputs/rfis_per_month.png", dpi=150)
print("Chart saved to outputs/rfis_per_month.png")

print("\n" + "=" * 60)
print("ANALYSIS COMPLETE")
print("=" * 60)
