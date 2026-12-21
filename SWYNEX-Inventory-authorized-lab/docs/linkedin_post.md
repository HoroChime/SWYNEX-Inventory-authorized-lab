Completed Task 1 of my @SWYNEX Technologies cybersecurity internship: Inventory authorized lab (simulated defensive incident response lab).

What I did:
- Documented the fictional lab scope and asset owners
- Built a small Python script that turns 24 synthetic alerts into an asset inventory: 3 assets, with alert counts, severity split, sources and first/last seen
- Rejected and logged bad records (blank values, invalid severity, duplicate alert IDs) instead of silently fixing them
- Validated with normal, empty-input and constraint-violation tests, recording expected vs observed results and evidence

Key takeaway: an inventory is only trustworthy if bad data is flagged, not quietly cleaned.

All data is synthetic. No real systems or accounts were used.

Repo: <PASTE GITHUB LINK>

#SWYNEX #Internship #CyberSecurity #IncidentResponse #SOC
