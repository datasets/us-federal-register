# Fact check: us-federal-register

Claims to check: the README lede, "What stands out" and caveats, the `description` and the two `views`.

Rebuild from the archive: `python3 scripts/build.py && git diff --stat data/` (must be unchanged).

Independent checks in `archive/*-yearly.json` (count per year key): final_rules 1995 4,747, 2024 3,248, 2025 2,441 (the minimum of 1995-2025), 2026 2,843 (to 18 December); proposed_rules 2025 1,498 (the minimum); executive_orders 2025 239, 2021 93, 2024 18, 2020 68; 1994 final_rules 128. The live API should agree: https://www.federalregister.gov/api/v1/documents/facets/yearly?conditions[type][]=RULE

Claims not in the data: the licence (17 U.S.C. 105).
