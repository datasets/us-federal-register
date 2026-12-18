"""Write datapackage.json (metadata only; data comes from scripts/build.py)."""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
F = lambda name, type_, desc, **kw: {"name": name, "type": type_, "description": desc, **kw}
P = "published in the Federal Register in the period (by publication date)"
COUNTS = [
    F("final_rules", "integer", f"Final rules {P}: regulations that take effect."),
    F("significant_final_rules", "integer", "Of the final rules, those the Federal Register API flags as significant under Executive Order 12866 through their Unified Agenda (RIN) entry; coverage is incomplete, especially in early years (1995 looks low)."),
    F("proposed_rules", "integer", f"Proposed rules {P}."),
    F("notices", "integer", f"Notices {P} (meetings, applications, guidance and other announcements)."),
    F("presidential_documents", "integer", f"Presidential documents {P}: executive orders, proclamations, memoranda and others."),
    F("executive_orders", "integer", f"Executive orders {P}."),
    F("complete", "boolean", "False for the latest period, which is still running."),
]
pkg = {
    "name": "us-federal-register",
    "title": "US Federal Regulations per Year: Final Rules, Proposed Rules and Executive Orders",
    "description": "The US published 2,400 final rules in 2025, the fewest of any year since 1995 and half as many as then, and 239 executive orders, more than in any other year since 1995. Final rules, significant rules, proposed rules, notices, presidential documents and executive orders published in the Federal Register each year and month since 1995. Updated monthly.",
    "status": "monitored",
    "version": "2026.12.0",
    "keywords": [
        "number of federal regulations per year", "Federal Register final rules by year", "US regulation count",
        "executive orders per year", "deregulation data", "proposed rules per year", "significant regulations",
        "Trump executive orders 2025", "federal rulemaking statistics", "Federal Register documents by month",
        "regulatory activity United States", "notices Federal Register",
    ],
    "licenses": [{
        "name": "US-PD",
        "title": "Public domain in the United States: Federal Register content is a work of the US federal government (17 U.S.C. 105)",
        "path": "https://www.law.cornell.edu/uscode/text/17/105",
    }],
    "sources": [
        {"title": "Office of the Federal Register (National Archives) and Government Publishing Office, Federal Register API: document counts by type, yearly and monthly facets",
         "path": "https://www.federalregister.gov/developers/documentation/api/v1"},
        {"title": "Example query: final rules per year",
         "path": "https://www.federalregister.gov/api/v1/documents/facets/yearly?conditions%5Btype%5D%5B%5D=RULE"},
    ],
    "upkeep": {
        "mode": "living", "refresh": "monthly", "workflow": ".github/workflows/update.yml", "maxLagDays": 45,
        "gate": {"resources": {
            "federal-register-yearly": {"key": "year", "dateField": "year", "maxKeyLoss": 0, "minRows": 32},
            "federal-register-monthly": {"key": "month", "dateField": "month", "maxKeyLoss": 0, "minRows": 384},
        }},
    },
    "resources": [
        {"path": "data/federal-register-yearly.csv", "name": "federal-register-yearly", "title": "Federal Register documents by type, per year since 1995",
         "mediatype": "text/csv", "encoding": "utf-8",
         "schema": {"fields": [F("year", "integer", "Calendar year of publication.")] + COUNTS, "primaryKey": ["year"]}},
        {"path": "data/federal-register-monthly.csv", "name": "federal-register-monthly", "title": "Federal Register documents by type, per month since January 1995",
         "mediatype": "text/csv", "encoding": "utf-8",
         "schema": {"fields": [F("month", "yearmonth", "Month of publication (YYYY-MM).")] + COUNTS, "primaryKey": ["month"]}},
    ],
    "views": [
        {
            "name": "final-rules-per-year",
            "title": "The US published fewer final rules in 2025 than in any year since 1995",
            "description": "Final rules published in the Federal Register each year, 1995 to 2025. 2,441 in 2025, against 4,747 in 1995 and 3,248 in 2024.",
            "resourceName": "federal-register-yearly",
            "specType": "plot",
            "spec": {
                "height": 340, "marginLeft": 50,
                "x": {"tickFormat": "d", "label": None},
                "y": {"grid": True, "label": "Final rules published", "domain": [0, 5200]},
                "marks": [{"type": "line", "x": "year", "y": "final_rules", "stroke": "#111827", "filter": [{"field": "complete", "eq": True}]},
                          {"type": "dot", "x": "year", "y": "final_rules", "fill": "#111827", "r": 2.5, "filter": [{"field": "complete", "eq": True}]}],
            },
        },
        {
            "name": "executive-orders-per-year",
            "title": "239 executive orders were published in 2025, more than in any other year since 1995",
            "description": "Executive orders published in the Federal Register each year, 1995 to 2025, by publication date. The most before 2025 was 93, in 2021.",
            "resourceName": "federal-register-yearly",
            "specType": "plot",
            "spec": {
                "height": 300, "marginLeft": 50,
                "x": {"tickFormat": "d", "label": None},
                "y": {"grid": True, "label": "Executive orders published"},
                "marks": [{"type": "line", "x": "year", "y": "executive_orders", "stroke": "#111827", "filter": [{"field": "complete", "eq": True}]},
                          {"type": "dot", "x": "year", "y": "executive_orders", "fill": "#111827", "r": 2.5, "filter": [{"field": "complete", "eq": True}]}],
            },
        },
    ],
}
(ROOT / "datapackage.json").write_text(json.dumps(pkg, indent=2, ensure_ascii=False) + "\n")
