import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])

run = client.actor("forbearing_alchemy/polymarket-prediction-markets-scraper").call(
    run_input={
        "searchQuery": "",
        "activeOnly": True,
        "maxMarkets": 15,
        "minVolumeUsd": 50000,
    }
)

for market in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(f"[{market.get('yesProbabilityPct')}% YES | ${market.get('volumeUsd'):,.0f}] {market.get('question')}")
