"""PydanticAI B2B lead enrichment and live SMTP verification agent."""

from __future__ import annotations

import asyncio
import os
import sys
from pathlib import Path

from pydantic_ai import Agent, RunContext

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from pydantic_ai_suprsonic.tools import EnrichedLead, SuprsonicDeps

agent = Agent(
    os.environ.get("PYDANTIC_AI_MODEL", "openai:gpt-4o-mini"),
    deps_type=SuprsonicDeps,
    output_type=EnrichedLead,
    system_prompt="Enrich the domain and verify the email via Suprsonic. Only set deliverable=True if status=valid and not catch_all.",
)


@agent.tool
async def enrich_company(ctx: RunContext[SuprsonicDeps], domain: str) -> dict:
    return await ctx.deps.post("/v1/companies/find", {"domain": domain})


@agent.tool
async def verify_email(ctx: RunContext[SuprsonicDeps], email: str) -> dict:
    return await ctx.deps.post("/v1/emails/verify", {"email": email})


async def main(domain: str, email: str) -> None:
    res = await agent.run(f"Enrich {domain} and verify {email}.", deps=SuprsonicDeps.from_env())
    print(res.output.model_dump_json(indent=2))


if __name__ == "__main__":
    dom = sys.argv[1] if len(sys.argv) > 1 else "suprsonic.ai"
    addr = sys.argv[2] if len(sys.argv) > 2 else "support@suprsonic.ai"
    asyncio.run(main(dom, addr))
