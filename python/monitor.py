"""Follow new SEDAR+ filings and post alerts for the ones you care about.

    ALERT_WEBHOOK_URL=https://hooks.slack.com/... \\
    python monitor.py --tickers SHOP,RY --forms "Material change report,News release"

Remembers its place in sedar_cursor.txt, so it can be stopped and restarted without missing filings.
Without ALERT_WEBHOOK_URL, matching filings are printed instead.
"""
import argparse
import os
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path

import requests

from sedar import SedarAPI

parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
parser.add_argument("--tickers", default="", help="comma-separated tickers to follow (default: all)")
parser.add_argument("--issuers", default="", help="comma-separated SEDAR+ profile numbers to follow")
parser.add_argument("--forms", default="", help="comma-separated filing types (default: all)")
parser.add_argument("--every", type=int, default=300, help="seconds between checks once caught up (default 300)")
parser.add_argument("--cursor-file", default="sedar_cursor.txt")
args = parser.parse_args()

tickers = {t.strip().upper() for t in args.tickers.split(",") if t.strip()}
issuers = {i.strip() for i in args.issuers.split(",") if i.strip()}
forms = tuple(f.strip() for f in args.forms.split(",") if f.strip())
webhook = os.environ.get("ALERT_WEBHOOK_URL")
cursor_file = Path(args.cursor_file)


def wanted(filing):
    if tickers or issuers:
        symbols = {s.split(":")[0] for s in filing["symbols"]}
        if not (symbols & tickers or filing["issuer_key"] in issuers):
            return False
    return not forms or (filing["form_description"] or "").startswith(forms)


def alert(filing):
    text = (f"{filing['company_name']}: {filing['form_description']} ({filing['date_filed']}) "
            f"https://sedarfilings.ca/filings/{filing['filing_id']}")
    if webhook:
        requests.post(webhook, json={"text": text}, timeout=30)
    else:
        print(text)


api = SedarAPI()
cursor = cursor_file.read_text().strip() if cursor_file.exists() else None
since = None if cursor else (datetime.now(timezone.utc) - timedelta(hours=1)).isoformat()  # first run: the last hour
while True:
    page = api.feed(cursor=cursor, since=since)
    for filing in page["results"]:
        if wanted(filing):
            alert(filing)
    cursor, since = page["next_cursor"], None
    cursor_file.write_text(cursor)  # saved after the page is handled, so a crash never skips filings
    if not page["has_more"]:
        time.sleep(args.every)
