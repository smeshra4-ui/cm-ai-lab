# RFI Analysis Report

Canyon View Medical Office Building (Fictional)
Data as of October 30, 2026 | Calendar days | Void RFIs excluded

---

## Summary

The RFI log contains 250 entries: 221 Closed, 17 Open, and 12 Void. The 12 Void RFIs were excluded from every calculation below because they were withdrawn or duplicated and never required an answer.

---

## 1. Response Time by Discipline

Structural RFIs are answered the fastest (5.2 days on average), while Fire Protection takes the longest (11.3 days). The overall average across all closed RFIs is 8.4 calendar days.

| Discipline | Avg Days | Median Days | Count |
|---|---|---|---|
| Fire Protection | 11.3 | 9.0 | 19 |
| Mechanical | 10.7 | 10.0 | 37 |
| Electrical | 9.6 | 8.0 | 29 |
| Plumbing | 9.4 | 9.5 | 12 |
| Architectural | 7.8 | 5.0 | 68 |
| Civil | 6.6 | 5.0 | 21 |
| Structural | 5.2 | 4.0 | 35 |

![Average Days to Answer by Discipline](outputs/avg_days_by_discipline.png)

### Response Time by Assignee

The Owner is the slowest to respond (17.3 days on average, but only 8 RFIs). The MEP Engineer handles the most RFIs (93) and averages 10.2 days. Structural Engineer is the fastest at 5.0 days.

| Assigned To | Avg Days | Median Days | Count |
|---|---|---|---|
| Owner | 17.3 | 11.0 | 8 |
| MEP Engineer | 10.2 | 9.0 | 93 |
| Architect | 7.0 | 5.0 | 66 |
| Civil Engineer | 6.6 | 5.0 | 21 |
| Structural Engineer | 5.0 | 4.0 | 33 |

---

## 2. Past-Due Open RFIs

Of the 17 open RFIs, **13 are past due** as of October 30, 2026. The oldest has been waiting 211 days (RFI-079, a light fixture question assigned to the MEP Engineer). Ten of the 13 past-due items are assigned to the MEP Engineer, which signals a bottleneck.

| RFI | Discipline | Subject | Assigned To | Days Overdue |
|---|---|---|---|---|
| RFI-079 | Electrical | Light fixture type missing in Room 213 | MEP Engineer | 211 |
| RFI-093 | Mechanical | RTU-2 curb dimension mismatch | MEP Engineer | 190 |
| RFI-124 | Fire Protection | Fire riser room clearance | MEP Engineer | 163 |
| RFI-122 | Mechanical | Smoke damper access at corridor Level 2 | MEP Engineer | 161 |
| RFI-139 | Mechanical | VAV box access clearance in Room 425 | MEP Engineer | 149 |
| RFI-145 | Mechanical | Condensate drain routing at Level 2 | MEP Engineer | 141 |
| RFI-155 | Mechanical | Exhaust fan EF-1 location | MEP Engineer | 130 |
| RFI-158 | Plumbing | Sink rough-in height in Room 336 | MEP Engineer | 120 |
| RFI-176 | Mechanical | RTU-12 curb dimension mismatch | MEP Engineer | 100 |
| RFI-224 | Electrical | Receptacle heights in Exam 312 | MEP Engineer | 36 |
| RFI-233 | Electrical | Receptacle heights in Exam 118 | MEP Engineer | 21 |
| RFI-243 | Electrical | Receptacle heights in Exam 104 | MEP Engineer | 1 |
| RFI-248 | Architectural | Window sill height in Room 334 | Architect | 1 |

---

## 3. RFIs Submitted per Month

Submissions peaked in May 2026 (32 RFIs), which lines up with mid-construction when trades overlap and coordination questions spike. Early months (Nov-Dec 2025) had the fewest, as expected for the start of a project.

| Month | RFIs |
|---|---|
| Nov 2025 | 5 |
| Dec 2025 | 17 |
| Jan 2026 | 18 |
| Feb 2026 | 13 |
| Mar 2026 | 24 |
| Apr 2026 | 24 |
| May 2026 | 32 |
| Jun 2026 | 24 |
| Jul 2026 | 19 |
| Aug 2026 | 25 |
| Sep 2026 | 18 |
| Oct 2026 | 19 |

---

## 4. Custom Analysis: Do High-Priority RFIs Actually Get Answered Faster?

**Why this matters:** Priority labels (High = 3-day due date, Medium = 7 days, Low = 10 days) only help a project if the design team actually responds faster to urgent items. If they don't, the PM needs to enforce the system differently.

**Prompt used:** "Analyze whether High-priority RFIs are actually answered faster than Medium and Low. Compare the average response time for each priority level against their due dates. Show what percentage of each priority level was answered late. Save a chart comparing actual vs. expected response times."

### Results

| Priority | Avg Days | Due In | Late % |
|---|---|---|---|
| High | 5.4 | 3 days | 75.4% (46 of 61) |
| Medium | 9.0 | 7 days | 46.7% (56 of 120) |
| Low | 11.1 | 10 days | 40.0% (16 of 40) |

![Priority vs Response Time](outputs/priority_vs_response.png)

### Key Finding

The priority system is working in relative terms: High-priority RFIs do get answered fastest (5.4 days), followed by Medium (9.0) and Low (11.1). But in absolute terms, all three priority levels overshoot their due dates on average. High-priority RFIs miss their 3-day target by nearly 2.5 days, and 75% of them are answered late.

For a PM, this means: the design team is prioritizing correctly (they respond to urgent items first) but not fast enough. At an OAC meeting, you would flag that three out of four High-priority RFIs miss their due date, and push for faster turnaround on the most critical items.
