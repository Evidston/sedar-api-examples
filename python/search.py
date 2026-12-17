"""Search SEDAR+ filings.

    python search.py --ticker RY --form "Annual information form"
    python search.py --company "Brookfield" --date-from 2025-01-01
    python search.py --q '"going concern" lithium -spodumene' --date-from 2025-01-01 --limit 50
"""
import argparse
import itertools

from sedar import SedarAPI

parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
parser.add_argument("--ticker", help="e.g. RY, or XYZ:CSE")
parser.add_argument("--company", help="part of the company name")
parser.add_argument("--issuer", help="SEDAR+ profile number, e.g. 000102129")
parser.add_argument("--q", help='keywords inside the filing: "exact phrase", OR, -exclude')
parser.add_argument("--form", help='filing type, e.g. "News release", "MD&A", "Material change report"')
parser.add_argument("--date-from", help="YYYY-MM-DD")
parser.add_argument("--date-to", help="YYYY-MM-DD")
parser.add_argument("--lang", choices=["en", "fr"])
parser.add_argument("--limit", type=int, default=25, help="most filings to list (default 25)")
args = parser.parse_args()

api = SedarAPI()
filings = api.search(ticker=args.ticker, company=args.company, issuer=args.issuer, q=args.q, form=args.form,
                     date_from=args.date_from, date_to=args.date_to, lang=args.lang)
for filing in itertools.islice(filings, args.limit):
    print(f"{filing['date_filed']}  {filing['company_name'] or '':40.40}  {filing['form_description'] or '':35.35}  "
          f"https://sedarfilings.ca/filings/{filing['filing_id']}")
