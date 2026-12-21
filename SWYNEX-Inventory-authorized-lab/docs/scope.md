# Scope, Owners and Assumptions

**Project:** Defensive incident response lab (simulated) - Inventory authorized lab
**Nature:** Fictional practice case. No real client, account, credential or production system was accessed.

## Lab scope
- In scope: the three fictional assets present in `input/practice-data.csv`: LAB-01, LAB-02, LAB-03.
- Telemetry sources in scope: lab-endpoint, lab-gateway, lab-service.
- Out of scope: any asset not appearing in the supplied file, real networks, live scanning.

## Asset owners (synthetic)
The supplied data has no owner field. Owners in `docs/asset_owners.csv` are **synthetic assumptions** I added; they are not from the input.

| Asset | Owner (fictional) |
|---|---|
| LAB-01 | Lab Operations |
| LAB-02 | Network Team |
| LAB-03 | Endpoint Team |

## Input assumptions (from data-dictionary.csv)
- 24 records, 6 fields: alert_id, timestamp, asset, event, severity, source.
- `alert_id` is text, format ALERT-NNNN, unique.
- `timestamp` is ISO 8601 UTC (YYYY-MM-DDTHH:MM:SSZ).
- `severity` values low / medium / high. The dictionary gives only one example ("medium"), so this three-value set is **my documented constraint**, inferred from the data.
- Missing or invalid values are rejected and logged, never silently replaced.
