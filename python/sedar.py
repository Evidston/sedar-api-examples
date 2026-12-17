"""A small client for the SEDAR API by sedarfilings.ca (https://sedarfilings.ca/api)."""
import os
import time

import requests

API = "https://api.sedarfilings.ca/v1"


class SedarAPI:
    def __init__(self, api_key=None):
        key = api_key or os.environ.get("SEDAR_API_KEY")
        if not key:
            raise SystemExit("Set SEDAR_API_KEY to your API key (sf_live_...)")
        self.session = requests.Session()
        self.session.headers["Authorization"] = "Bearer " + key

    def get(self, path, timeout=60, **params):
        """GET a JSON endpoint, waiting and retrying when the per-minute limit is reached."""
        params = {k: v for k, v in params.items() if v not in (None, "")}
        while True:
            response = self.session.get(API + path, params=params, timeout=timeout)
            if response.status_code == 429 and "Retry-After" in response.headers:
                time.sleep(int(response.headers["Retry-After"]))
                continue
            response.raise_for_status()
            return response.json()

    def search(self, **filters):
        """Every filing matching the filters, newest first (a search returns at most 10,000)."""
        page = 1
        while True:
            result = self.get("/filings", page=page, page_size=100, **filters)
            yield from result["results"]
            if page * result["page_size"] >= min(result["total"], 10_000):
                return
            page += 1

    def document(self, filing_id):
        """The filing's original document, as bytes."""
        response = self.session.get(f"{API}/filings/{filing_id}/document", timeout=300)
        response.raise_for_status()
        return response.content

    def feed(self, cursor=None, since=None, page_size=1000):
        """One page of the feed of filings, in the order they were received."""
        return self.get("/feed", timeout=120, cursor=cursor, since=since, page_size=page_size)
