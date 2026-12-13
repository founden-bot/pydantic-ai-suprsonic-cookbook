"""PydanticAI typed competitor intelligence agent backed by Suprsonic."""

from __future__ import annotations

import asyncio
import os
import sys
from pathlib import Path

from pydantic_ai import Agent, RunContext

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from pydantic_ai_suprsonic.tools import CompetitorBrief, SuprsonicDeps

agent = Agent(
    os.environ.get("PYDANTIC_AI_MODEL", "openai:gpt-4o-mini"),
    deps_type=SuprsonicDeps,
    output_type=CompetitorBrief,
    system_prompt="Research the requested company using Suprsonic tools and return a verified CompetitorBrief.",
)


@agent.tool
async def search_web(ctx: RunContext[SuprsonicDeps], query: str) -> dict:
    return await ctx.deps.post("/v1/search", {"query": query, "mode": "serp", "num_results": 4})


@agent.tool
async def scrape_url(ctx: RunContext[SuprsonicDeps], url: str) -> dict:
    return await ctx.deps.post("/v1/scrape", {"url": url, "mode": "fast", "output": "markdown"})


@agent.tool
async def site_intel(ctx: RunContext[SuprsonicDeps], domain: str) -> dict:
    return await ctx.deps.post("/v1/sites/intel", {"domain": domain, "mode": "overview"})


async def main(domain: str) -> None:
    res = await agent.run(f"Build a verified CompetitorBrief for {domain}.", deps=SuprsonicDeps.from_env())
    print(res.output.model_dump_json(indent=2))


if __name__ == "__main__":
    asyncio.run(main(sys.argv[1] if len(sys.argv) > 1 else "suprsonic.ai"))
