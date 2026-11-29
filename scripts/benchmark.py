"""Measure time to first token and output speed of an OpenAI-compatible server."""
import argparse
import statistics
import time

from openai import OpenAI

PROMPTS = [
    "Explain what a VPN does.",
    "Write five tips for creating a strong password.",
    "Summarise why multi-factor authentication matters.",
]


def measure(client, model: str, prompt: str, max_tokens: int):
    start = time.perf_counter()
    first = None
    tokens = 0
    stream = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": prompt}],
        max_tokens=max_tokens,
        temperature=0,
        stream=True,
        stream_options={"include_usage": True},
    )
    for chunk in stream:
        if chunk.usage:
            tokens = chunk.usage.completion_tokens
        if chunk.choices and first is None:
            delta = chunk.choices[0].delta
            if delta.content or getattr(delta, "reasoning_content", None) or getattr(delta, "reasoning", None):
                first = time.perf_counter()
    end = time.perf_counter()
    if first is None or tokens < 2 or end <= first:
        raise RuntimeError("No usable streamed output or token usage from the server")
    return (first - start) * 1000, (tokens - 1) / (end - first)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--base-url", default="http://localhost:8000/v1")
    p.add_argument("--model", required=True)
    p.add_argument("--label", required=True, help="for example BF16, FP8 or NVFP4")
    p.add_argument("--runs", type=int, default=3)
    p.add_argument("--max-tokens", type=int, default=256)
    a = p.parse_args()
    client = OpenAI(base_url=a.base_url, api_key="not-needed-locally")
    measure(client, a.model, PROMPTS[0], 16)  # warm up
    results = [measure(client, a.model, q, a.max_tokens) for _ in range(a.runs) for q in PROMPTS]
    ttft, speed = (statistics.median(column) for column in zip(*results))
    print(f"| {a.label} | {ttft:.0f} ms | {speed:.1f} tokens/s |")


if __name__ == "__main__":
    main()
