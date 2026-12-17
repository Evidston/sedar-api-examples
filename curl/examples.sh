#!/usr/bin/env sh
# SEDAR API from the command line. Set SEDAR_API_KEY first.
API=https://api.sedarfilings.ca/v1
AUTH="Authorization: Bearer $SEDAR_API_KEY"

# Royal Bank of Canada's filings this year
curl -H "$AUTH" "$API/filings?ticker=RY&date_from=2026-01-01&page_size=10"

# Annual information forms that mention lithium and "going concern"
curl -G -H "$AUTH" "$API/filings" \
  --data-urlencode 'q=lithium "going concern"' \
  --data-urlencode 'form=Annual information form'

# Find a company, listed or private, then list its filings by SEDAR+ profile number
curl -H "$AUTH" "$API/companies?q=alzia"
curl -H "$AUTH" "$API/companies/000102129"
curl -H "$AUTH" "$API/filings?issuer=000102129"

# Tickers, filing types, one filing and its document
curl -H "$AUTH" "$API/tickers?q=shopify"
curl -H "$AUTH" "$API/filing-types"
# curl -H "$AUTH" "$API/filings/FILING_ID"
# curl -L -H "$AUTH" -o filing.pdf "$API/filings/FILING_ID/document"

# The feed: every filing in the order received; pass next_cursor back as cursor
curl -G -H "$AUTH" "$API/feed" --data-urlencode "since=2026-12-01T00:00:00Z" --data-urlencode "page_size=100"

# This month's usage
curl -H "$AUTH" "$API/usage"
