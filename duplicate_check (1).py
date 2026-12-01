"""
duplicate_check.py
Checks rfi_log.csv for three kinds of duplicates:
  1. Any RFI number that appears more than once
  2. Any rows that are exact copies of each other
  3. Possible duplicate questions: same subject within 14 calendar days
"""

import pandas as pd

# Load the RFI log
df = pd.read_csv("rfi_log.csv", parse_dates=["date_submitted", "date_required", "date_answered"])

print("=" * 60)
print("DUPLICATE CHECK RESULTS")
print("=" * 60)

# --- Check 1: Repeated RFI numbers ---
print("\n1. REPEATED RFI NUMBERS")
rfi_counts = df["rfi_id"].value_counts()
repeats = rfi_counts[rfi_counts > 1]
if repeats.empty:
    print("   None found. Every RFI number is unique.")
else:
    print(f"   Found {len(repeats)} repeated RFI numbers:")
    for rfi, count in repeats.items():
        print(f"   - {rfi} appears {count} times")

# --- Check 2: Exact duplicate rows ---
print("\n2. EXACT DUPLICATE ROWS")
exact_dupes = df[df.duplicated(keep=False)]
if exact_dupes.empty:
    print("   None found. No two rows are identical.")
else:
    print(f"   Found {len(exact_dupes)} rows that are exact copies.")

# --- Check 3: Possible duplicate questions (same subject within 14 days) ---
print("\n3. POSSIBLE DUPLICATE QUESTIONS (same subject within 14 days)")
print("   Looking for RFIs with the same subject submitted within 14 calendar days...\n")

# Sort by subject and date so we can compare within each subject group
df_sorted = df.sort_values(["subject", "date_submitted"])

possible_dupes = []
for subject, group in df_sorted.groupby("subject"):
    if len(group) < 2:
        continue
    # Compare each pair within the group
    dates = group["date_submitted"].values
    ids = group["rfi_id"].values
    for i in range(len(group)):
        for j in range(i + 1, len(group)):
            days_apart = (dates[j] - dates[i]) / pd.Timedelta(days=1)
            if days_apart <= 14:
                possible_dupes.append({
                    "rfi_1": ids[i],
                    "rfi_2": ids[j],
                    "subject": subject,
                    "days_apart": int(days_apart),
                    "date_1": str(dates[i])[:10],
                    "date_2": str(dates[j])[:10]
                })

if possible_dupes:
    print(f"   Found {len(possible_dupes)} possible duplicate pairs:\n")
    for d in possible_dupes:
        print(f"   {d['rfi_1']} and {d['rfi_2']}")
        print(f"     Subject: {d['subject']}")
        print(f"     Dates: {d['date_1']} and {d['date_2']} ({d['days_apart']} days apart)")
        print()
else:
    print("   None found.")

print("=" * 60)
print("DONE")
