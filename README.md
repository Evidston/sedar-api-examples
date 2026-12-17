# SEDAR API examples

Code examples for the [SEDAR API by sedarfilings.ca](https://sedarfilings.ca/api): search, download and monitor
Canadian SEDAR+ filings from your own software.

- More than 3.4 million filings and 10+ years of history, from over 23,000 filers on SEDAR and SEDAR+
- Companies listed on the TSX, TSX Venture Exchange, CSE and Cboe Canada, plus private companies, investment funds and ETFs
- Search by ticker, company, SEDAR+ profile number, filing type, date and language
- Keyword search inside the full text of filings
- The original documents (mostly PDFs)
- A cursor-based feed of new filings within minutes of publication

API reference: <https://api.sedarfilings.ca/docs> · OpenAPI: <https://api.sedarfilings.ca/openapi.json>

## Getting an API key

API access is a paid plan, priced by volume and use case.
[Contact sales](https://sedarfilings.ca/contact?topic=sales), then create a key on your
[sedarfilings.ca account page](https://sedarfilings.ca/account). Set it in your environment:

```sh
export SEDAR_API_KEY=sf_live_...
```

## Examples

| Folder | Example | What it does |
|---|---|---|
| [`curl/`](curl/examples.sh) | `examples.sh` | Every endpoint from the command line |
| [`python/`](python/) | `search.py` | Search filings by ticker, company, keyword, filing type and date |
| | `download.py` | Download a company's filings (e.g. every annual information form) |
| | `monitor.py` | Follow the feed of new filings and post alerts to a Slack or Teams webhook |
| [`javascript/`](javascript/) | `search.mjs` | Search filings from Node.js 18+ (no dependencies) |

```sh
cd python
pip install -r requirements.txt
python search.py --ticker RY --form "Annual information form"
python search.py --q '"going concern" lithium' --date-from 2025-01-01
python download.py --ticker SHOP --form "MD&A" --limit 4
ALERT_WEBHOOK_URL=https://hooks.slack.com/... python monitor.py --tickers SHOP,RY --forms "Material change report,News release"
```

## Guides

- [SEDAR API: how to get SEDAR+ filings programmatically](https://sedarfilings.ca/guides/sedar-api)
- [How to search and download SEDAR filings with Python](https://sedarfilings.ca/guides/download-sedar-filings-python)
- [How to monitor new SEDAR+ filings in real time](https://sedarfilings.ca/guides/monitor-new-sedar-filings)
- [Using SEDAR filings in AI applications and RAG](https://sedarfilings.ca/guides/sedar-filings-for-ai)

## Attribution

Products that show SEDAR API data to their users must credit it as "Source: sedarfilings.ca" or "Data provided by
sedarfilings.ca". See the [API terms](https://sedarfilings.ca/api/terms).

## Licence

The example code in this repository is released under the MIT licence (see [LICENSE](LICENSE)). It does not grant
access to the API or its data, which are covered by the API terms.
