"""Policy search: Nemotron embeddings, with keyword search as a fallback."""
import math
import os
import re
import sys
from functools import lru_cache

EMBED_MODEL = os.getenv("EMBED_MODEL", "nvidia/nemotron-3.5-embed-1b")


def words(text: str) -> set[str]:
    return set(re.findall(r"\w{3,}", text.lower()))


def keyword_search(query: str, sections: list[str], top_k: int = 2) -> list[str]:
    scored = sorted(((len(words(query) & words(s)), s) for s in sections), reverse=True)
    return [s for score, s in scored if score > 0][:top_k]


def embed(texts: list[str], input_type: str) -> list[list[float]]:
    from openai import OpenAI

    client = OpenAI(
        base_url=os.getenv("EMBED_BASE_URL", "https://integrate.api.nvidia.com/v1"),
        api_key=os.environ["NVIDIA_API_KEY"],
        timeout=30,
    )
    reply = client.embeddings.create(
        model=EMBED_MODEL, input=texts, extra_body={"input_type": input_type}
    )
    return [item.embedding for item in reply.data]


@lru_cache(maxsize=4)
def embed_sections(sections: tuple[str, ...]) -> list[list[float]]:
    return embed(list(sections), "passage")


def cosine(a: list[float], b: list[float]) -> float:
    norm = math.hypot(*a) * math.hypot(*b)
    return sum(x * y for x, y in zip(a, b)) / norm if norm else 0.0


def search(query: str, sections: list[str], top_k: int = 2) -> list[str]:
    if os.getenv("NVIDIA_API_KEY"):
        try:
            q = embed([query], "query")[0]
            vectors = embed_sections(tuple(sections))
            ranked = sorted(zip((cosine(q, v) for v in vectors), sections), reverse=True)
            return [s for _, s in ranked][:top_k]
        except Exception as exc:  # keep the helpdesk usable if the endpoint fails
            print(f"Embedding search failed, using keywords: {exc}", file=sys.stderr)
    return keyword_search(query, sections, top_k)
