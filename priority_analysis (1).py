"""
priority_analysis.py
Step 5: Custom question - Are High priority RFIs really answered faster
than Medium and Low?

A project manager needs to know if the priority system actually works.
If High-priority RFIs don't get answered faster, the priority labels
are meaningless and need to be enforced.

Uses calendar days. Void RFIs excluded.
"""

import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import os

os.makedirs("outputs", exist_ok=True)

# Load data
df = pd.read_csv("rfi_log.csv", parse_dates=["date_submitted", "date_required", "date_answered"])

# Remove Void RFIs
df = df[df["status"] != "Void"].copy()

# Only closed RFIs have answer dates
closed = df[df["status"] == "Closed"].copy()
closed["days_to_answer"] = (closed["date_answered"] - closed["date_submitted"]).dt.days

# --- Analysis by priority ---
priority_stats = closed.groupby("priority")["days_to_answer"].agg(["mean", "median", "min", "max", "count"])
priority_stats.columns = ["avg_days", "median_days", "min_days", "max_days", "count"]
priority_stats = priority_stats.round(2)

# Reorder: High, Medium, Low
priority_order = ["High", "Medium", "Low"]
priority_stats = priority_stats.reindex(priority_order)

print("=" * 60)
print("PRIORITY ANALYSIS: Are High-priority RFIs answered faster?")
print("=" * 60)
print(f"\nDue dates by priority level:")
print("  High = 3 days  |  Medium = 7 days  |  Low = 10 days\n")
print(priority_stats.to_string())

# How many exceeded their due date?
closed["days_overdue"] = (closed["date_answered"] - closed["date_required"]).dt.days
late = closed[closed["days_overdue"] > 0]
late_by_priority = late.groupby("priority").size()
total_by_priority = closed.groupby("priority").size()
late_pct = (late_by_priority / total_by_priority * 100).round(1).reindex(priority_order)

print(f"\nPercentage answered LATE (past due date):")
for p in priority_order:
    pct = late_pct.get(p, 0)
    total = total_by_priority.get(p, 0)
    late_count = late_by_priority.get(p, 0)
    print(f"  {p}: {pct}% ({late_count} of {total})")

# Save results
priority_stats.to_csv("outputs/priority_analysis.csv")

# --- Chart: average days by priority with due-date lines ---
fig, ax = plt.subplots(figsize=(8, 6))

colors_map = {"High": "#E94560", "Medium": "#FF6B35", "Low": "#00B4D8"}
bar_colors = [colors_map[p] for p in priority_order]
bars = ax.bar(priority_order, priority_stats["avg_days"], color=bar_colors, width=0.5)

# Add value labels
for bar in bars:
    height = bar.get_height()
    ax.text(bar.get_x() + bar.get_width() / 2., height + 0.2,
            f"{height:.1f} days", ha="center", va="bottom", fontsize=12, fontweight="bold")

# Add due-date reference lines
due_dates = {"High": 3, "Medium": 7, "Low": 10}
for i, p in enumerate(priority_order):
    ax.plot([i - 0.3, i + 0.3], [due_dates[p], due_dates[p]],
            color="black", linewidth=2, linestyle="--")
    ax.text(i + 0.32, due_dates[p], f"Due: {due_dates[p]}d", fontsize=9, va="center")

ax.set_xlabel("Priority Level", fontsize=12)
ax.set_ylabel("Average Days to Answer", fontsize=12)
ax.set_title("Do High-Priority RFIs Actually Get Answered Faster?", fontsize=13)
ax.set_ylim(0, max(priority_stats["avg_days"]) + 3)
plt.tight_layout()
plt.savefig("outputs/priority_vs_response.png", dpi=150)
print("\nChart saved to outputs/priority_vs_response.png")

print("\n" + "=" * 60)
print("KEY FINDING")
print("=" * 60)
high_avg = priority_stats.loc["High", "avg_days"]
med_avg = priority_stats.loc["Medium", "avg_days"]
low_avg = priority_stats.loc["Low", "avg_days"]
print(f"High-priority RFIs average {high_avg:.1f} days (due in 3).")
print(f"Medium-priority RFIs average {med_avg:.1f} days (due in 7).")
print(f"Low-priority RFIs average {low_avg:.1f} days (due in 10).")
if high_avg < med_avg < low_avg:
    print("The priority system IS working: higher priority = faster response.")
else:
    print("The priority system is NOT fully working as intended.")
