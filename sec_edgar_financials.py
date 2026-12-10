import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])

run = client.actor("forbearing_alchemy/sec-edgar-filing-extractor").call(
    run_input={
        "tickers": ["AAPL", "NVDA", "MSFT"],
        "formTypes": ["10-K", "10-Q", "8-K"],
        "maxFilingsPerCompany": 5,
        "includeFinancialFacts": True,
    }
)

for company in client.dataset(run["defaultDatasetId"]).iterate_items():
    rev = (company.get("latestAnnualGaapMetrics") or {}).get("revenue", {}).get("value")
    print(f"{company.get('ticker')} ({company.get('companyName')}) | Latest Annual Revenue: {rev}")
