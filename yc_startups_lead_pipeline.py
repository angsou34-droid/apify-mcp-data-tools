import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])

# Step 1: Pull active Y Combinator AI startups
yc_run = client.actor("forbearing_alchemy/ycombinator-startup-directory-scraper").call(
    run_input={"searchQuery": "AI", "activeOnly": True, "isHiringOnly": True, "maxCompanies": 20}
)
startups = list(client.dataset(yc_run["defaultDatasetId"]).iterate_items())
websites = [s["website"] for s in startups if s.get("website")][:10]

# Step 2: Enrich their domains with public business emails & LinkedIn profiles
enrich_run = client.actor("forbearing_alchemy/b2b-company-contact-enricher").call(
    run_input={"domains": websites, "scanContactAndAboutPages": True, "maxConcurrency": 5}
)
for lead in client.dataset(enrich_run["defaultDatasetId"]).iterate_items():
    print(lead.get("domain"), "->", lead.get("emails"), lead.get("socialProfiles", {}).get("linkedin"))
