"""Download Federal Register document counts per year and per month from the Federal Register API.

One facet call per series and period (yearly, monthly), saved as archive/{series}-{period}.json:
final rules (RULE), significant final rules (RULE with significant=1), proposed rules (PRORULE), notices (NOTICE),
presidential documents (PRESDOCU) and executive orders (PRESDOCU, executive_order). No key needed.

    python3 scripts/fetch.py
"""
import json, pathlib, urllib.parse, urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
API = "https://www.federalregister.gov/api/v1/documents/facets/{period}?"
SERIES = {
    "final_rules": [("conditions[type][]", "RULE")],
    "significant_final_rules": [("conditions[type][]", "RULE"), ("conditions[significant]", "1")],
    "proposed_rules": [("conditions[type][]", "PRORULE")],
    "notices": [("conditions[type][]", "NOTICE")],
    "presidential_documents": [("conditions[type][]", "PRESDOCU")],
    "executive_orders": [("conditions[type][]", "PRESDOCU"), ("conditions[presidential_document_type][]", "executive_order")],
}


def main():
    sources = {}
    for name, params in SERIES.items():
        for period in ("yearly", "monthly"):
            url = API.format(period=period) + urllib.parse.urlencode(params)
            req = urllib.request.Request(url, headers={"User-Agent": "datahub.io data bot"})
            with urllib.request.urlopen(req, timeout=60) as r:
                data = json.loads(r.read())
            if not isinstance(data, dict) or len(data) < (30 if period == "yearly" else 380):
                raise SystemExit(f"{name} {period}: unexpected response")
            (ROOT / "archive" / f"{name}-{period}.json").write_text(json.dumps(data, indent=1, sort_keys=True) + "\n")
            sources[f"{name}-{period}"] = url
    (ROOT / "archive" / "sources.json").write_text(json.dumps(sources, indent=2) + "\n")
    print("fetched", len(sources), "facets")


if __name__ == "__main__":
    main()
