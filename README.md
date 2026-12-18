The US published 2,441 final rules in 2025, the fewest in any year since at least 1995 and about half the 4,747 of 1995. The same year 239 executive orders were published, more than in any other year since 1995. This dataset counts the documents published in the Federal Register, the US government's daily journal of regulations, each year and each month since 1995: final rules, significant final rules, proposed rules, notices, presidential documents and executive orders.

## What stands out

- **The fewest new rules in three decades.** Final rules fell from about 4,800 a year in the late 1990s to about 3,000 to 3,400 a year from 2017 to 2024, then to 2,441 in 2025. 2026 is already higher, with 2,843 to 18 December.
- **Fewer proposed rules too.** 1,498 proposed rules were published in 2025, also the fewest since 1995.
- **An executive-order surge.** 239 executive orders were published in 2025, against a previous high of 93 in 2021 and 18 to 68 a year in 1995-2024 otherwise.

## Data

- `data/federal-register-yearly.csv`: one row per year since 1995.
- `data/federal-register-monthly.csv`: one row per month since January 1995.

Both have final rules, significant final rules (flagged significant under Executive Order 12866 through their Unified Agenda entry), proposed rules, notices, presidential documents and executive orders, and a flag for the latest period, which is still running.

## Caveats

- **A count is not a measure of burden.** A final rule can be a one-line correction or a 1,000-page regulation, and some final rules remove regulations; the count shows the pace of rulemaking, not its size or direction.
- **By publication date.** Documents are counted when published in the Federal Register, so an executive order signed in late December can count in the next year.
- **Significant rules are an approximation.** The flag comes from the rule's Unified Agenda entry, not from a record of White House review, and is incomplete in early years.
- **Starts in 1995.** The Federal Register's online records begin in 1994 but are incomplete that year (128 final rules), so 1994 is left out.

## Source and licence

Office of the Federal Register (National Archives) and the Government Publishing Office, [Federal Register API](https://www.federalregister.gov/developers/documentation/api/v1), yearly and monthly document counts by type, retrieved 18 December 2026; the API responses and the queries used are archived in `archive/`.

Public domain. Federal Register content is a work of the US federal government, which has no copyright under [17 U.S.C. 105](https://www.law.cornell.edu/uscode/text/17/105). Credit: "Source: Federal Register (federalregister.gov), Office of the Federal Register."

Changes made here: the API's counts by type joined into one yearly and one monthly table, 1994 left out, and the running period flagged.

## Upkeep

Living, updated monthly. A GitHub Action (`.github/workflows/update.yml`) runs on the 2nd of each month, re-queries the API, rebuilds `data/`, runs the data gate and commits, and opens an issue so the figures quoted here and in the charts are updated when a year completes.
