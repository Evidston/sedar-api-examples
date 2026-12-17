"""Download SEDAR+ filings' original documents.

    python download.py --ticker SHOP --form "MD&A" --limit 4
    python download.py --issuer 000102129 --out alzia
"""
import argparse
import itertools
import re
from pathlib import Path

from sedar import SedarAPI

EXTENSIONS = {"application/pdf": ".pdf", "text/html": ".html", "text/plain": ".txt"}

parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
parser.add_argument("--ticker")
parser.add_argument("--company")
parser.add_argument("--issuer", help="SEDAR+ profile number")
parser.add_argument("--form", help='filing type, e.g. "Annual information form"')
parser.add_argument("--date-from")
parser.add_argument("--date-to")
parser.add_argument("--limit", type=int, default=10)
parser.add_argument("--out", default="filings", help="folder to save into (default: filings)")
args = parser.parse_args()

api = SedarAPI()
out = Path(args.out)
out.mkdir(parents=True, exist_ok=True)
filings = api.search(ticker=args.ticker, company=args.company, issuer=args.issuer, form=args.form,
                     date_from=args.date_from, date_to=args.date_to)
for filing in itertools.islice(filings, args.limit):
    if not filing["has_document"]:
        print("not ready yet:", filing["filing_id"])
        continue
    name = re.sub(r"[^\w.-]+", "_", f"{filing['date_filed']}_{filing['form_description'] or 'filing'}_{filing['filing_id']}")
    path = out / (name + EXTENSIONS.get(filing["document_type"], ""))
    if not path.exists():
        path.write_bytes(api.document(filing["filing_id"]))
    print(path)
