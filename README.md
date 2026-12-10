# Apify MCP Data Tools — Ready-to-Run Live Web Data for Claude, Cursor, OpenAI & n8n

A curated starter kit of **10 fast, zero-maintenance, official-API & pure-HTTP Apify MCP tools** designed specifically for AI Agents (**Claude Desktop, Cursor, Windsurf, OpenAI Agents, LangGraph**) and automation workflows (**n8n, Make.com, Clay**).

Every tool below runs in **2–4 seconds**, requires **zero login cookies**, returns clean compact JSON built for LLM context windows, and uses transparent **Pay-Per-Event** pricing (no wasted monthly subscriptions).

---

## Available MCP Tools (10 Live Endpoints)

| Category | Tool Name | What It Extracts | Apify Store / MCP Link |
| :--- | :--- | :--- | :--- |
| **Prediction Markets** | **Polymarket Scraper** | Live Yes/No odds, 24h & total USD volume, liquidity & end dates via Gamma API | [Run / Connect MCP](https://apify.com/forbearing_alchemy/polymarket-prediction-markets-scraper) |
| **Startup Leads / VC** | **Y Combinator Companies Scraper** | 5,000+ YC startups filtered by batch (`W26`, `S25`, `W25`), industry, keyword & hiring status | [Run / Connect MCP](https://apify.com/forbearing_alchemy/ycombinator-startup-directory-scraper) |
| **Wall Street / Finance** | **SEC EDGAR Filings Scraper** | Official US SEC `10-K`, `10-Q`, `8-K` archive links & structured US-GAAP metrics (Revenue, Net Income, Cash, EPS) | [Run / Connect MCP](https://apify.com/forbearing_alchemy/sec-edgar-filing-extractor) |
| **E-Commerce Intel** | **Shopify Store Scraper** | Platform detection, 30+ apps (Klaviyo, Meta Pixel, Gorgias, BNPL), live SKU pricing stats & free-shipping thresholds | [Run / Connect MCP](https://apify.com/forbearing_alchemy/ecom-store-tech-auditor) |
| **B2B Lead Gen** | **Website Email & Contact Scraper** | Categorized business emails (`sales`/`support`), phone numbers, LinkedIn & CRM signals from domain + `/contact` | [Run / Connect MCP](https://apify.com/forbearing_alchemy/b2b-company-contact-enricher) |
| **Technical SEO & GEO** | **SEO Audit & llms.txt Checker** | 404 broken links, meta tags, H1s, JSON-LD Schema.org, `robots.txt` AI bot blocks (`GPTBot`/`ClaudeBot`) & `/llms.txt` | [Run / Connect MCP](https://apify.com/forbearing_alchemy/website-seo-schema-auditor) |
| **Competitive Intel** | **SaaS Pricing Page Monitor** | Pricing tiers, currencies, seat/usage billing flags & SHA-256 change-detection hashes | [Run / Connect MCP](https://apify.com/forbearing_alchemy/saas-pricing-changelog-monitor) |
| **Email Security / DNS** | **SPF, DMARC, MX & SSL Checker** | Mail provider (`Google Workspace`/`M365`), SPF strictness, DMARC policy & live SSL expiry days | [Run / Connect MCP](https://apify.com/forbearing_alchemy/domain-dns-ssl-email-security-auditor) |
| **News & Podcasts** | **Substack, Podcast & RSS Scraper** | Clean articles, Substack issues, podcast MP3 audio URLs & keyword-filtered RSS/Atom entries | [Run / Connect MCP](https://apify.com/forbearing_alchemy/rss-podcast-newsletter-feed-extractor) |
| **Open Source / Dev** | **GitHub Repository Scraper** | Stars, forks, SPDX license compliance, latest release notes & Maintenance Health Score (0–100) | [Run / Connect MCP](https://apify.com/forbearing_alchemy/github-repo-health-release-auditor) |

---

## 5-Second MCP Setup (Claude Desktop & Cursor)

### 1. Claude Desktop (`claude_desktop_config.json`)
Copy [`claude_desktop_config.json`](./claude_desktop_config.json) and insert your free Apify API token:

```json
{
  "mcpServers": {
    "apify-data-tools": {
      "command": "npx",
      "args": [
        "-y",
        "@apify/actors-mcp-server",
        "--actors",
        "forbearing_alchemy/polymarket-prediction-markets-scraper,forbearing_alchemy/ycombinator-startup-directory-scraper,forbearing_alchemy/sec-edgar-filing-extractor,forbearing_alchemy/ecom-store-tech-auditor,forbearing_alchemy/b2b-company-contact-enricher,forbearing_alchemy/website-seo-schema-auditor"
      ],
      "env": {
        "APIFY_TOKEN": "YOUR_APIFY_API_TOKEN"
      }
    }
  }
}
```

### 2. Cursor (`.cursor/mcp.json`)
See [`cursor_mcp.json`](./cursor_mcp.json) — drop it into your project root and restart Cursor MCP servers.

---

## Ready-to-Run Python & Agent Examples

- **Live Polymarket Odds Tracker**: [`polymarket_odds_agent.py`](./polymarket_odds_agent.py)
- **YC AI Startups -> Enriched B2B Leads Pipeline**: [`yc_startups_lead_pipeline.py`](./yc_startups_lead_pipeline.py)
- **Automated SEC 10-K / 8-K & GAAP Extraction**: [`sec_edgar_financials.py`](./sec_edgar_financials.py)

```bash
pip install apify-client
export APIFY_TOKEN="YOUR_APIFY_API_TOKEN"
python polymarket_odds_agent.py
```

---

## Popular Example Prompts Once Connected via MCP

- *"Pull the top 20 active Polymarket prediction markets with >$100k volume and highlight markets that moved most in the last 24 hours."*
- *"Find 50 active Y Combinator AI startups currently hiring, then extract their public sales emails and LinkedIn URLs."*
- *"Get the latest 10-K and 8-K SEC filings plus annual Revenue and Operating Cash Flow for AAPL, NVDA, and MSFT."*
- *"Audit these 10 Shopify competitor domains for Klaviyo, Meta Pixel, BNPL apps, median SKU price, and free-shipping threshold."*

---

## License
MIT License — free to use, fork, and integrate into your own AI Agents and automation pipelines.
