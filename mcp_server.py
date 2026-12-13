"""
Apify Commercial Data MCP Server (forbearing_alchemy)
Exposes official-API & pure-HTTP Apify Actors as native MCP tools for
Claude Desktop, Cursor, Windsurf, and OpenAI Agents.
Requires APIFY_TOKEN environment variable (free $5/mo credit at apify.com).
"""

import os
from typing import Any

import httpx
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("apify-commercial-data-tools")

APIFY_API_BASE = "https://api.apify.com/v2/acts"


def _run_actor_sync(actor_slug: str, actor_input: dict[str, Any], timeout_secs: int = 90) -> list[dict[str, Any]]:
    token = os.environ.get("APIFY_TOKEN", "").strip()
    if not token:
        raise ValueError("Missing APIFY_TOKEN environment variable. Get a free token at https://console.apify.com/settings/integrations")
    url = f"{APIFY_API_BASE}/forbearing_alchemy~{actor_slug}/run-sync-get-dataset-items"
    with httpx.Client(timeout=timeout_secs, follow_redirects=True) as client:
        resp = client.post(url, params={"token": token}, json=actor_input)
        resp.raise_for_status()
        data = resp.json()
        return data if isinstance(data, list) else [data]


@mcp.tool()
def search_us_federal_contracts(
    keywords: list[str],
    award_category: str = "contracts",
    min_award_amount_usd: int = 100000,
    start_date: str = "2026-01-01",
    end_date: str = "2026-12-31",
    max_awards: int = 20,
) -> list[dict[str, Any]]:
    """Search U.S. Federal government contracts, defense awards, and grants from USAspending.gov."""
    return _run_actor_sync(
        "usaspending-federal-contracts-scraper",
        {
            "keywords": keywords,
            "awardCategory": award_category,
            "startDate": start_date,
            "endDate": end_date,
            "minAwardAmountUsd": min_award_amount_usd,
            "maxAwards": max_awards,
        },
    )


@mcp.tool()
def get_fda_recalls(
    category: str = "food",
    classification: str = "Class I",
    search_query: str = "",
    max_recalls: int = 20,
) -> list[dict[str, Any]]:
    """Fetch official U.S. FDA enforcement recalls for food, drug, or medical device products."""
    return _run_actor_sync(
        "openfda-drug-food-recalls-scraper",
        {
            "category": category,
            "classification": classification,
            "searchQuery": search_query,
            "maxRecalls": max_recalls,
        },
    )


@mcp.tool()
def get_cpsc_product_recalls(
    product_name: str = "battery",
    recall_date_start: str = "2024-01-01",
    max_recalls: int = 20,
) -> list[dict[str, Any]]:
    """Fetch official U.S. CPSC consumer product safety recalls, hazards, UPCs, and retailers."""
    return _run_actor_sync(
        "cpsc-consumer-product-recalls-scraper",
        {
            "productName": product_name,
            "recallDateStart": recall_date_start,
            "maxRecalls": max_recalls,
        },
    )


@mcp.tool()
def track_sec_form4_insider_trades(
    tickers: list[str],
    max_filings_per_company: int = 5,
    transaction_codes: list[str] | None = None,
) -> list[dict[str, Any]]:
    """Extract live U.S. SEC EDGAR Form 4 executive insider purchases (P) and sales (S)."""
    return _run_actor_sync(
        "sec-form4-insider-trading-tracker",
        {
            "tickers": tickers,
            "maxFilingsPerCompany": max_filings_per_company,
            "transactionCodes": transaction_codes or [],
        },
    )


@mcp.tool()
def get_polymarket_live_odds(
    search_query: str = "",
    min_volume_usd: int = 10000,
    max_markets: int = 20,
) -> list[dict[str, Any]]:
    """Get live Polymarket prediction market probabilities, 24h volume, and liquidity."""
    return _run_actor_sync(
        "polymarket-prediction-markets-scraper",
        {
            "searchQuery": search_query,
            "activeOnly": True,
            "minVolumeUsd": min_volume_usd,
            "maxMarkets": max_markets,
        },
    )


@mcp.tool()
def get_kalshi_regulated_odds(
    search_query: str = "",
    status: str = "open",
    max_markets: int = 20,
) -> list[dict[str, Any]]:
    """Get live CFTC-regulated Kalshi prediction market odds, spreads, and open interest."""
    return _run_actor_sync(
        "kalshi-prediction-markets-scraper",
        {
            "searchQuery": search_query,
            "status": status,
            "maxMarkets": max_markets,
            "minVolume": 0,
        },
    )


@mcp.tool()
def search_yc_startups(
    search_query: str = "AI",
    is_hiring_only: bool = True,
    max_companies: int = 25,
) -> list[dict[str, Any]]:
    """Search 5,000+ Y Combinator startups by keyword, batch, and active hiring status."""
    return _run_actor_sync(
        "ycombinator-startup-directory-scraper",
        {
            "batches": [],
            "searchQuery": search_query,
            "isHiringOnly": is_hiring_only,
            "activeOnly": True,
            "maxCompanies": max_companies,
        },
    )


@mcp.tool()
def audit_shopify_store(
    store_urls: list[str],
    include_catalog_pricing: bool = True,
) -> list[dict[str, Any]]:
    """Audit Shopify/D2C stores for installed apps (Klaviyo, Meta Pixel, BNPL) and SKU pricing."""
    return _run_actor_sync(
        "ecom-store-tech-auditor",
        {
            "storeUrls": store_urls,
            "includeCatalogPricing": include_catalog_pricing,
            "maxConcurrency": 3,
        },
    )


@mcp.tool()
def audit_npm_pypi_package_cves(
    packages: list[str],
    ecosystem: str = "npm",
    include_vulnerabilities: bool = True,
) -> list[dict[str, Any]]:
    """Audit NPM or PyPI packages for weekly/monthly downloads and Google OSV.dev CVEs."""
    return _run_actor_sync(
        "npm-pypi-package-stats-advisory-scraper",
        {
            "ecosystem": ecosystem,
            "packages": packages,
            "includeVulnerabilities": include_vulnerabilities,
            "maxConcurrency": 5,
        },
    )


@mcp.tool()
def discover_trending_mcp_github_repos(
    topic_or_keyword: str = "mcp",
    created_within_days: int = 60,
    min_stars: int = 20,
    max_repos: int = 20,
) -> list[dict[str, Any]]:
    """Discover breakout GitHub AI/MCP repositories ranked by stars-per-day growth velocity."""
    return _run_actor_sync(
        "github-trending-mcp-velocity-tracker",
        {
            "topicOrKeyword": topic_or_keyword,
            "language": "",
            "createdWithinDays": created_within_days,
            "minStars": min_stars,
            "rankByVelocity": True,
            "maxRepos": max_repos,
        },
    )


if __name__ == "__main__":
    mcp.run()
