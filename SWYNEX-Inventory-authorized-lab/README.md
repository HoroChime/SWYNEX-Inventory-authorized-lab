# SWYNEX Internship - Inventory authorized lab

Simulated defensive incident response lab. Inputs are fictional practice data.

## Workflow
`input/practice-data.csv` -> `working/` copy -> `scripts/build_inventory.py` -> `output/asset_inventory.csv` (+ `rejected_records.csv`)

## Run
```
python3 scripts/build_inventory.py input/practice-data.csv output
```

## Result
3 assets inventoried from 24 alerts: LAB-01 (9), LAB-02 (7), LAB-03 (8). All three have at least one high-severity alert.

![Inventory and validation](docs/screenshots/inventory_and_validation.png)

(Image rendered from the script's CSV outputs, not a terminal capture.)

## Validation
See `validation/validation-template_completed.csv` and `validation/evidence/`:
- T01 normal input - PASS
- T02 empty input (and T02b blank asset) - PASS
- T03 invalid severity + duplicate alert_id - PASS

## Decisions and limitations
- Asset owners are synthetic assumptions (the input has no owner field).
- The allowed severity set (low/medium/high) is inferred from the data, not defined in the data dictionary.
- Small dataset (24 rows); the script reads the whole file into memory.
- Passes only reflect the cases tested here.
- No real data, credentials or personal information used.

## Requirements
Python 3.8+ (standard library only).

## Docs
`docs/scope.md`, `docs/changes.md`, `docs/submission_checklist.md`, `docs/project_explanation.md`, `docs/linkedin_post.md`
