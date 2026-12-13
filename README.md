# Apify MCP Data Tools — 21 Production-Ready Official-API & Pure-HTTP Tools for Claude, Cursor, OpenAI & n8n

A production suite of **21 fast, zero-maintenance, official-API & pure-HTTP Apify MCP tools** built for AI Agents (**Claude Desktop, Cursor, Windsurf, OpenAI Agents, LangGraph**) and automation workflows (**n8n, Make.com, Clay**).

Every tool below runs on **official public REST/XML APIs or clean HTTP** (zero login cookies, zero fragile browser scraping), returns compact structured JSON tailored for LLM context windows, maintains **100% live run reliability**, and uses transparent **Pay-Per-Event** pricing.

---

## Available MCP Tools (21 Live Commercial Endpoints)

### 1. U.S. Government, Federal Contracts & Regulatory Compliance (Official Gov APIs)
| Category | Tool Name | What It Extracts | Apify Store / MCP Link |
| :--- | :--- | :--- | :--- |
| **GovCon / B2B** | **USAspending.gov Scraper** | U.S. Federal government contracts, defense awards & grants (recipient, USD value, agency, NAICS, dates) | [Run / Connect MCP](https://apify.com/forbearing_alchemy/usaspending-federal-contracts-scraper) |
| **Medical / Food** | **OpenFDA Recalls Scraper** | Official U.S. FDA Class I, II & III drug, medical device & food enforcement recalls | [Run / Connect MCP](https://apify.com/forbearing_alchemy/openfda-drug-food-recalls-scraper) |
| **E-Com Safety** | **US CPSC Recalls Scraper** | Official U.S. CPSC consumer product recalls, hazards, UPCs, affected units, retailers & remedies | [Run / Connect MCP](https://apify.com/forbearing_alchemy/cpsc-consumer-product-recalls-scraper) |

### 2. Wall Street, Prediction Markets & DeFi Intelligence
| Category | Tool Name | What It Extracts | Apify Store / MCP Link |
| :--- | :--- | :--- | :--- |
| **Insider Trading** | **SEC Form 4 Scraper** | Live U.S. SEC EDGAR Form 4 CEO/CFO insider buys (`P`), sales (`S`), share counts & USD values | [Run / Connect MCP](https://apify.com/forbearing_alchemy/sec-form4-insider-trading-tracker) |
| **SEC Financials** | **SEC EDGAR Filings Scraper** | Official U.S. SEC `10-K`, `10-Q`, `8-K` archive links & structured US-GAAP financial facts | [Run / Connect MCP](https://apify.com/forbearing_alchemy/sec-edgar-filing-extractor) |
| **Prediction Markets** | **Polymarket Scraper** | Live Yes/No odds, 24h & total USD volume, liquidity & 1-day price shifts via Gamma API | [Run / Connect MCP](https://apify.com/forbearing_alchemy/polymarket-prediction-markets-scraper) |
| **Regulated Odds** | **Kalshi Scraper** | Live CFTC-regulated Kalshi event markets, Yes/No bid-ask spreads, volume & open interest | [Run / Connect MCP](https://apify.com/forbearing_alchemy/kalshi-prediction-markets-scraper) |
| **DeFi / Crypto** | **DeFiLlama TVL & Yields Scraper** | Live DeFi protocol TVL, 1d/7d capital flows, chain rankings & top APY yield pools | [Run / Connect MCP](https://apify.com/forbearing_alchemy/defillama-tvl-yields-scraper) |

### 3. Startup Deal Sourcing, Jobs, Apps & Developer Velocity
| Category | Tool Name | What It Extracts | Apify Store / MCP Link |
| :--- | :--- | :--- | :--- |
| **Startup Leads / VC** | **Y Combinator Companies Scraper** | 5,000+ YC startups filtered by batch, industry, keyword & active hiring status | [Run / Connect MCP](https://apify.com/forbearing_alchemy/ycombinator-startup-directory-scraper) |
| **AI / MCP Velocity** | **GitHub Trending AI & MCP Scraper** | Breakout GitHub repositories ranked by `starsPerDay` growth velocity, language & topic | [Run / Connect MCP](https://apify.com/forbearing_alchemy/github-trending-mcp-velocity-tracker) |
| **AppSec / OSS** | **NPM & PyPI Downloads & OSV CVEs** | Official weekly/monthly package downloads, licenses, maintainers & Google OSV.dev CVEs | [Run / Connect MCP](https://apify.com/forbearing_alchemy/npm-pypi-package-stats-advisory-scraper) |
| **Open Source / Dev** | **GitHub Repository Health Scraper** | Stars, forks, SPDX license compliance, latest release notes & Maintenance Health Score | [Run / Connect MCP](https://apify.com/forbearing_alchemy/github-repo-health-release-auditor) |
| **Tech Launches** | **Hacker News Scraper** | Live Top Stories, Show HN startup launches & YC hiring jobs via official Firebase API | [Run / Connect MCP](https://apify.com/forbearing_alchemy/hacker-news-jobs-launches-scraper) |
| **Mobile Apps** | **Apple App Store Reviews Scraper** | App ratings, metadata & user reviews filtered by app ID and country storefront | [Run / Connect MCP](https://apify.com/forbearing_alchemy/apple-app-store-reviews-scraper) |
| **Remote Hiring** | **RemoteOK Tech Jobs Scraper** | Live remote engineering/AI jobs with USD salary ranges, company names, tags & apply URLs | [Run / Connect MCP](https://apify.com/forbearing_alchemy/remoteok-tech-jobs-scraper) |

### 4. E-Commerce, SaaS Competitive Intel, SEO & B2B Enrichment
| Category | Tool Name | What It Extracts | Apify Store / MCP Link |
| :--- | :--- | :--- | :--- |
| **E-Commerce Intel** | **Shopify Store Scraper** | Platform detection, 30+ apps (Klaviyo, Meta Pixel, Gorgias, BNPL), live SKU pricing & offers | [Run / Connect MCP](https://apify.com/forbearing_alchemy/ecom-store-tech-auditor) |
| **B2B Lead Gen** | **Website Email & Contact Scraper** | Categorized business emails (`sales`/`support`), phone numbers, LinkedIn & CRM signals | [Run / Connect MCP](https://apify.com/forbearing_alchemy/b2b-company-contact-enricher) |
| **Technical SEO & GEO** | **SEO Audit & llms.txt Checker** | 404 broken links, meta tags, JSON-LD Schema.org, AI bot `robots.txt` rules & `/llms.txt` | [Run / Connect MCP](https://apify.com/forbearing_alchemy/website-seo-schema-auditor) |
| **Competitive Intel** | **SaaS Pricing Page Monitor** | Pricing tiers, currencies, seat/usage billing flags & SHA-256 change-detection hashes | [Run / Connect MCP](https://apify.com/forbearing_alchemy/saas-pricing-changelog-monitor) |
| **Email Security / DNS** | **SPF, DMARC, MX & SSL Checker** | Mail provider (`Google Workspace`/`M365`), SPF strictness, DMARC policy & SSL expiry days | [Run / Connect MCP](https://apify.com/forbearing_alchemy/domain-dns-ssl-email-security-auditor) |
| **News & Podcasts** | **Substack, Podcast & RSS Scraper** | Clean articles, Substack issues, podcast MP3 audio URLs & keyword-filtered RSS/Atom feeds | [Run / Connect MCP](https://apify.com/forbearing_alchemy/rss-podcast-newsletter-feed-extractor) |

---

## 5-Second MCP Setup (Claude Desktop & Cursor)

### 1. Claude Desktop (`claude_desktop_config.json`)
Copy [`claude_desktop_config.json`](./claude_desktop_config.json) and insert your free Apify API token (add any of the 21 `forbearing_alchemy/*` slugs above):

```json
{
  "mcpServers": {
    "apify-data-tools": {
      "command": "npx",
      "args": [
        "-y",
        "@apify/actors-mcp-server",
        "--actors",
        "forbearing_alchemy/usaspending-federal-contracts-scraper,forbearing_alchemy/sec-form4-insider-trading-tracker,forbearing_alchemy/polymarket-prediction-markets-scraper,forbearing_alchemy/kalshi-prediction-markets-scraper,forbearing_alchemy/ycombinator-startup-directory-scraper,forbearing_alchemy/ecom-store-tech-auditor"
      ],
      "env": {
        "APIFY_TOKEN": "YOUR_APIFY_API_TOKEN"
      }
    }
  }
}
```

### 2. Run Locally as a Native Python MCP Server (`mcp_server.py`)
Prefer running a lightweight local stdio MCP server directly with Claude Desktop or Cursor?

```bash
pip install -r requirements.txt
export APIFY_TOKEN="YOUR_APIFY_API_TOKEN"
python mcp_server.py
```

### 3. Cursor (`.cursor/mcp.json`)
See [`cursor_mcp.json`](./cursor_mcp.json) — drop it into your project root and restart Cursor MCP servers.

---

## 1-Click n8n Automation Workflow Templates

Import these ready-to-run JSON workflows directly into **n8n** (*Workflows -> Import from File*) and set `APIFY_TOKEN`:

- **SEC Form 4 Executive Insider Buy Alerts (12h Schedule -> Filter Code `P` -> Slack/Telegram)**: [`n8n-templates/sec-form4-insider-trading-alerts.json`](./n8n-templates/sec-form4-insider-trading-alerts.json)
- **Polymarket vs. Kalshi Live Odds Monitor (6h Parallel Fetch -> Merge)**: [`n8n-templates/polymarket-kalshi-odds-arbitrage-monitor.json`](./n8n-templates/polymarket-kalshi-odds-arbitrage-monitor.json)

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

- *"Pull the top 20 U.S. Federal cybersecurity contracts over $100k from USAspending.gov and rank the prime contractors."*
- *"Check latest SEC Form 4 executive buys & sales for NVDA, AAPL, and MSFT and highlight any C-suite open-market purchases."*
- *"Compare live Polymarket vs. Kalshi probabilities on Fed rate cuts and flag any odds spread above 3 percentage points."*
- *"Scan recent U.S. CPSC lithium battery recalls and FDA Class I food recalls from the last 6 months for brand compliance risk."*
- *"Find the fastest-growing MCP GitHub repos created in the last 60 days ranked by stars per day, plus audit `openai` and `langchain` NPM downloads & OSV CVEs."*

---

## License
MIT License — free to use, fork, and integrate into your own AI Agents and automation pipelines.
