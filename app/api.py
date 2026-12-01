"""Public API. Forwards questions to the agent served by `nat serve`."""
import os
from pathlib import Path

import httpx
from fastapi import Depends, FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field

AGENT_URL = os.getenv("AGENT_URL", "http://localhost:8001")
PAGE = Path(__file__).parent / "static" / "index.html"
app = FastAPI(title="IT Helpdesk Agent")


class Question(BaseModel):
    question: str = Field(min_length=3, max_length=2000)


async def ask_agent(question: str) -> str:
    async with httpx.AsyncClient(timeout=120) as client:
        r = await client.post(f"{AGENT_URL}/generate", json={"input_message": question})
        r.raise_for_status()
        return r.json()["value"]


def get_agent():
    return ask_agent


@app.get("/", include_in_schema=False)
def home():
    return FileResponse(PAGE)


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/ask")
async def ask(body: Question, agent=Depends(get_agent)):
    try:
        return {"answer": await agent(body.question)}
    except httpx.HTTPError as exc:
        raise HTTPException(502, "Agent unavailable") from exc
