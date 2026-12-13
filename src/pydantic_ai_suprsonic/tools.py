"""Typed PydanticAI dependencies, output schemas, and async Suprsonic tools."""

from __future__ import annotations

import os
from dataclasses import dataclass
from typing import Any

import httpx
from pydantic import BaseModel


class CompetitorBrief(BaseModel):
    company: str
    domain: str
    pricing_summary: str
    detected_tech_stack: list[str]
    key_differentiators: list[str]


class EnrichedLead(BaseModel):
    domain: str
    email: str
    deliverable: bool
    summary: str


@dataclass
class SuprsonicDeps:
    api_key: str
    base_url: str = "https://suprsonic.ai"

    @classmethod
    def from_env(cls) -> "SuprsonicDeps":
        key = os.environ.get("SUPRSONIC_API_KEY", "").strip()
        if not key:
            raise ValueError("Set SUPRSONIC_API_KEY (25 free credits at https://suprsonic.ai/get-api-key).")
        return cls(api_key=key)

    async def post(self, path: str, payload: dict[str, Any]) -> dict[str, Any]:
        async with httpx.AsyncClient(timeout=45.0) as client:
            r = await client.post(
                f"{self.base_url}{path}",
                headers={
                    "Authorization": f"Bearer {self.api_key}",
                    "Content-Type": "application/json",
                    "User-Agent": "pydantic-ai-suprsonic-cookbook/0.1.0",
                },
                json=payload,
            )
            r.raise_for_status()
            return r.json()
