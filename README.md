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

Ask a question:

    curl -X POST localhost:8080/ask -H 'content-type: application/json' -d '{"question": "How long does VPN access take?"}'

Tests: `pytest -q`. Evaluation (MCP server running): `nat eval --config_file configs/eval.yml`

## Limitations
- Sample policy data and tickets held in memory. Search uses Nemotron embeddings and falls back to keywords.
- No authentication. A learning project, not production software.
- NeMo Agent Toolkit is deprecated (October 2026), so a migration is planned work.

## More
- [File notes](docs/NOTES.md)
- [GPU lab](docs/GPU_LAB.md) (written, not yet run)

Status: in progress. Not yet measured against live NVIDIA models.
