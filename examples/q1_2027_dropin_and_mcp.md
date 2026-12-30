# PydanticAI + Suprsonic Q1 2027 Drop-In Migration & Hosted MCP Guide

Replace separate SerpAPI, Tavily, Firecrawl, ZeroBounce, and BuiltWith keys inside PydanticAI agents with **one Suprsonic key** (`pydantic-ai-suprsonic` + `suprsonic>=0.3.27` + Streamable HTTP MCP at `https://suprsonic.ai/v1/mcp`).

## Option A: Native Hosted MCP Server (Streamable HTTP, 29 Tools)

```python
import os
from pydantic_ai import Agent
from pydantic_ai.mcp import MCPServerStreamableHTTP

suprsonic = MCPServerStreamableHTTP(
    url="https://suprsonic.ai/v1/mcp",
    headers={"Authorization": f"Bearer {os.environ['SUPRSONIC_API_KEY']}"},
)
agent = Agent("anthropic:claude-sonnet-4-5", toolsets=[suprsonic])
```

## Option B: 1-Line Drop-In Python Clients (`suprsonic>=0.3.27`)

```python
from suprsonic import GoogleSearch, TavilyClient, FirecrawlApp

serp = GoogleSearch({"engine": "google", "q": "pydantic ai mcp tools 2027"}).get_dict()
tavily = TavilyClient().search("best web scraping api 2027", max_results=5)
doc = FirecrawlApp().scrape_url("https://suprsonic.ai/switch", params={"formats": ["markdown"]})
```

## Pricing (Zero Failed-Call Billing)

- 25 free credits on signup (no card): `uvx suprsonic login` or https://suprsonic.ai/get-api-key
- Failed calls cost 0 credits.
- Prepaid packs (valid 12 months, automatic Stripe invoice PDF): $9 (500 cr), $29 (2,500 cr), $99 (9,000 cr) or $29/mo Pro (7-day free trial) at https://suprsonic.ai/plans.
- Drop-in guides & volume rates ($3/1k Google SERP, $1-$5/1k Markdown scrape): https://suprsonic.ai/switch.
