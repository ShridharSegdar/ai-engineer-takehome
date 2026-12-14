# AI Engineer Take-Home Assignment - Route Lateness Analysis

**Author:** Shridhar Segdar  
**Date:** 2026-12-14  
**Recipient:** Priya, Ops Lead (Mumbai North)

## Deliverables

This repository contains the complete solution for the Cityflo take-home assignment:

### 1. DECISION.md
Complete decision record with:
- Executive summary and worst-three ranking (R-14, R-33, R-26)
- Decision rules applied (P90 > 8 min AND avg > 4 min)
- Borderline case analysis (R-35 exclusion due to waterlogging force majeure)
- Financial and operational cost matrix

### 2. decisions.jsonl
Steering ledger with load-bearing decisions mapped to transcript anchors:
- R-35 exclusion reasoning
- "Late" route definition criteria
- REC-114 application instructions

### 3. ai_engineer_server.py
MCP server implementing REC-114 reconciliation logic:
- `list_routes` - Shows all routes ranked by average lateness
- `analyze_route <route_id>` - Detailed analysis for specific route
- `get_ops_context` - Loads ops log for contextual awareness

## Key Findings

| Rank | Route | Avg Lateness | P90 Lateness |
|------|-------|--------------|--------------|
| #1   | R-14  | +8.07 min    | 14.0 min     |
| #2   | R-33  | +5.36 min    | 10.0 min     |
| #3   | R-26  | +4.51 min    | 9.0 min      |

**R-35 was excluded** from worst-three due to Wednesday SV Road waterlogging diversion (force majeure event).

## How to Run

```bash
python ai_engineer_server.py list_routes
python ai_engineer_server.py analyze_route R-14
python ai_engineer_server.py get_ops_context
```

## Data Sources

- `data/trips.csv` - GPS-derived trip data (5,292 rows)
- `data/schedule_v2.csv` - Route revised runtimes for REC-114 compliance
- `data/data_ops.txt` - Operational context (weather, incidents, etc.)