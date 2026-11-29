from app import search as s

SECTIONS = ["Password reset\nPasswords expire.", "Guest Wi-Fi\nAsk reception."]


def test_keyword_fallback_without_key(monkeypatch):
    monkeypatch.delenv("NVIDIA_API_KEY", raising=False)
    assert s.search("password", SECTIONS) == [SECTIONS[0]]


def test_ranks_by_embedding(monkeypatch):
    def fake(texts, input_type):
        return [[0.0, 1.0] if ("Wi-Fi" in t or "internet" in t) else [1.0, 0.0] for t in texts]

    monkeypatch.setenv("NVIDIA_API_KEY", "test")
    monkeypatch.setattr(s, "embed", fake)
    s.embed_sections.cache_clear()
    assert s.search("internet for visitors", SECTIONS, top_k=1) == [SECTIONS[1]]


def test_falls_back_when_endpoint_fails(monkeypatch):
    def broken(texts, input_type):
        raise RuntimeError("down")

    monkeypatch.setenv("NVIDIA_API_KEY", "test")
    monkeypatch.setattr(s, "embed", broken)
    assert s.search("password", SECTIONS) == [SECTIONS[0]]
