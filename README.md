# SWYNEX-Inventory-authorized-lab
Simulated defensive IR lab: asset inventory built from 24 synthetic alerts, with documented scope and owners, validation tests (expected vs observed) and a reproducible Python workflow. SWYNEX internship Task 1


All inputs are fictional, synthetic practice data. No real systems, accounts, credentials or personal information were used.

## Project purpose
Turn 24 synthetic lab alerts into an asset inventory, document the lab scope and asset owners, and prove the result with validation tests (expected vs observed, with evidence).

## Workflow (original -> working -> output)
`input/practice-data.csv` -> `working/practice-data_working.csv` (unchanged copy) -> `scripts/build_inventory.py` -> `output/asset_inventory.csv` (+ `output/rejected_records.csv`)

## How to run
Requires Python 3.8+ (standard library only).
```
python3 scripts/build_inventory.py input/practice-data.csv output
```

## Result
3 assets inventoried from 24 alerts: LAB-01 (9), LAB-02 (7), LAB-03 (8). All three have at least one high-severity alert. 0 records rejected.

![Inventory and validation](docs/screenshots/inventory_and_validation.png)

(Image rendered from the script's CSV outputs, not a terminal capture.)
<img width="1800" height="744" alt="inventory_and_validation" src="https://github.com/user-attachments/assets/793d19b5-16d5-4399-8c0d-23e0085c1c4f" />


## Validation
Full table: `validation/validation-template_completed.csv`. Evidence: `validation/evidence/`.

| Test | Case | Result |
|---|---|---|
| T01 | Normal input (24 records) | PASS |
| T02 | Empty input (header only) | PASS |
| T02b | Blank `asset` value | PASS |
| T03 | Invalid severity + duplicate `alert_id` | PASS |

## Scope, owners and assumptions
See `docs/scope.md` and `docs/asset_owners.csv`. Invalid or missing values are rejected and logged, never silently replaced.

## Decisions and limitations
- Asset owners are synthetic assumptions (the input has no owner field).
- The allowed severity set (low/medium/high) is inferred from the data, not defined in the data dictionary.
- Small dataset (24 rows); the script reads the whole file into memory.
- Passes only reflect the cases tested here.

## Repository layout
- `input/`: original files, untouched
- `working/`: working copy of the input
- `scripts/`: inventory script
- `output/`: inventory and rejected records
- `validation/`: test inputs, completed validation table, evidence logs
- `docs/`: scope, change log, checklist, explanation, LinkedIn draft, screenshot
