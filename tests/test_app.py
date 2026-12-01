import httpx
from fastapi.testclient import TestClient

from app.api import app, get_agent
from app.mcp_server import create_ticket, search_policies

client = TestClient(app)


def test_search_finds_policy(monkeypatch):
    monkeypatch.delenv("NVIDIA_API_KEY", raising=False)
    assert "90 days" in search_policies("When do passwords expire?")


def test_ticket_ids():
    assert "IT-0001" in create_ticket("VPN access")


def test_ask():
    async def fake(question):
        return "ok"
    app.dependency_overrides[get_agent] = lambda: fake
    assert client.post("/ask", json={"question": "hello"}).json() == {"answer": "ok"}


def test_agent_down():
    async def broken(question):
        raise httpx.ConnectError("down")
    app.dependency_overrides[get_agent] = lambda: broken
    assert client.post("/ask", json={"question": "hello"}).status_code == 502


def test_rejects_empty():
    assert client.post("/ask", json={"question": ""}).status_code == 422


def test_home_page():
    r = client.get("/")
    assert r.status_code == 200
    assert "IT Helpdesk" in r.text
