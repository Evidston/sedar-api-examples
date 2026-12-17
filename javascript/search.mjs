// Search SEDAR+ filings from Node.js 18+ (built-in fetch, no dependencies).
//   SEDAR_API_KEY=sf_live_... node search.mjs RY "Annual information form"
const API = "https://api.sedarfilings.ca/v1";
const key = process.env.SEDAR_API_KEY;
if (!key) throw new Error("Set SEDAR_API_KEY to your API key (sf_live_...)");

async function get(path, params = {}) {
  const url = new URL(API + path);
  for (const [name, value] of Object.entries(params)) if (value) url.searchParams.set(name, value);
  for (;;) {
    const response = await fetch(url, { headers: { Authorization: `Bearer ${key}` } });
    if (response.status === 429 && response.headers.has("retry-after")) {
      await new Promise((resolve) => setTimeout(resolve, Number(response.headers.get("retry-after")) * 1000));
      continue;
    }
    if (!response.ok) throw new Error(`${response.status}: ${await response.text()}`);
    return response.json();
  }
}

const [ticker = "RY", form] = process.argv.slice(2);
const result = await get("/filings", { ticker, form, page_size: 25 });
console.log(`${result.total}${result.total_is_capped ? "+" : ""} filings`);
for (const filing of result.results) {
  console.log(filing.date_filed, filing.company_name, "-", filing.form_description, `https://sedarfilings.ca/filings/${filing.filing_id}`);
}
