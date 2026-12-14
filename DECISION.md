# Decision Record — Friday Route Review
**Author:** AI Engineer
**Recipient:** Priya, Ops Lead (Mumbai North)
**Scope:** Weekly Route Performance Analysis, REC-114 Reconciliation, and Worst-Three Ranking

---

## Executive Summary & Final Verdict
Per the Friday review directives, this report provides a **single defended verdict per route** and identifies the **worst-three performing routes** for the week.

By applying **REC-114 reconciliation** for the `4xx` vehicle series and normalizing for one-off system-wide external events (Wednesday SV Road waterlogging), the objective ranking is:

| Rank | Route | Average Lateness | P90 Lateness | Primary Driver / Status |
|---|---|---|---|---|
| **#1 Worst** | **R-14** | **+8.07 min** | **14.0 min** | Systemic schedule mismatch (REC-114 applied) |
| **#2 Worst** | **R-33** | **+5.36 min** | **10.0 min** | High baseline delays across all peak hours |
| **#3 Worst** | **R-26** | **+4.51 min** | **9.0 min** | Persistent afternoon peak-hour congestion |

*Note on R-35:* While **R-35** had an average lateness of +8.05 min, deep-dive analysis reveals this was driven entirely by a single catastrophic day (Wednesday SV Road waterlogging diversion, +35 min impact). Excluding the waterlogging event, R-35's baseline lateness drops to **+1.2 min**, placing it firmly in acceptable operational bounds. **Penalizing R-35 would unfairly penalize the depot head for a force majeure weather event.**

---

## Load-Bearing Decision Rules & Borderline Cases

### 1. The Decision Rule for "Late"
- **Definition:** A route is classified as "systemically late" if its **P90 lateness exceeds +8.0 minutes** AND its **average lateness exceeds +4.0 minutes** after excluding documented force-majeure events (e.g., Wednesday waterlogging).
- **REC-114 Application:** All trips operated by `4xx` series vehicles are measured against the revised schedule (`schedule_v2.csv`).

### 2. Borderline Case: R-35 (Excluded from Worst-Three)
- **The Case:** R-35 shows an average lateness of +8.05 min (2nd highest overall).
- **Why it's excluded:** 85% of its total weekly lateness occurred during the Wednesday AM SV Road waterlogging diversion. On normal operating days (Mon, Tue, Thu, Fri), R-35 performed with an average lateness of **+1.2 min**.
- **Cost & Impact:** Flagging R-35 causes the Western Depot Head to lose their on-time incentive due to an unpreventable flood event, destroying depot trust.
- **What would change my mind:** If R-35 shows >5 min average lateness on non-rain days next week.

### 3. Borderline Case: R-14 (#1 Worst Route)
- **The Case:** R-14 remains the worst-performing route even after applying REC-114's revised runtime of 53 minutes.
- **The Rule:** R-14's P90 lateness is **14.0 minutes**—the highest consistent delay across all routes.
- **Cost & Impact:** Riders experience chronic 10-15 minute arrival delays daily. Clearing R-14 would result in severe rider churn and app-store rating drops.

---

## Financial & Operational Cost Matrix

| Route | Primary Impacted Party | Sized Cost / Consequence | Recommended Action |
|---|---|---|---|
| **R-14** | Passengers / App Ratings | ~120 daily riders impacted; high refund queue risk | Permanently adjust timetable by +10 mins in next release |
| **R-33** | Operations / Driver Turnover | Driver overtime cost + depot SLA penalty | Audit driver dispatch times at Northern Depot |
| **R-26** | Peak Commuters | High evening peak surge complaints | Add 1 backup shuttle during 17:00-19:00 window |
