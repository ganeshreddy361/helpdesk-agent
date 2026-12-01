# IT Helpdesk Knowledge Agent

An agent that answers IT policy questions and raises support tickets.

**Stack:** NVIDIA Nemotron via NIM, NeMo Agent Toolkit, MCP, FastAPI, pytest, GitHub Actions.

![Architecture](architecture.png)

## Run it
Needs Python 3.11-3.13 and an API key from build.nvidia.com.

    python3 -m venv .venv && source .venv/bin/activate
    pip install -r requirements.txt
    export NVIDIA_API_KEY="nvapi-your-key"

Then, each in its own terminal (with the environment activated; `nat serve` also needs the key):

    python app/mcp_server.py
    nat serve --config_file configs/workflow.yml --port 8001
    uvicorn app.api:app --port 8080

Open http://localhost:8080 for the chat page.

Or ask from the terminal:

    curl -X POST localhost:8080/ask -H 'content-type: application/json' -d '{"question": "How long does VPN access take?"}'

Tests: `pytest -q`. Evaluation (MCP server running): `nat eval --config_file configs/eval.yml`

## Limitations
- Sample policy data and tickets held in memory. Search uses Nemotron embeddings and falls back to keywords.
- No authentication. A learning project, not production software.
- NeMo Agent Toolkit is deprecated (October 2026), so a migration is planned work.

## More
- [File notes](docs/NOTES.md)
- [GPU lab](docs/GPU_LAB.md) (written, not yet run)

Status: in progress. GPU lab not yet run.

## Results
Measured 30 November 2026, Nemotron 3.5 Lightning (hosted NIM), 24 questions.

| Measure | Result |
| --- | --- |
| Answer accuracy (0-1) | 0.96 |
| Tool use (0-1) | 0.93 |
| Average time per question | 2.5 s |
| Average model calls per question | 2.08 |

The same model answers and grades, on sample data, so treat scores as indicative.
