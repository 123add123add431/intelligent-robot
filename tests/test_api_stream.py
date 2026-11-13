import pytest

@pytest.fixture
def mock_stream(monkeypatch):
    import main
    async def fake_stream(messages, *a, **k):
        for c in ["He", "llo"]:
            yield c
    monkeypatch.setattr(main, "stream_llm", fake_stream)

def test_stream_returns_chunks_and_done(client, mock_stream):
    with client.stream("POST", "/chat/stream",
                       json={"session_id": "s9", "message": "hi", "action": "chat"}) as r:
        assert r.status_code == 200
        assert r.headers["content-type"].startswith("text/event-stream")
        collected = "".join(list(r.iter_text()))
    assert "He" in collected and "llo" in collected
    assert "[DONE]" in collected
    h = client.get("/sessions/s9/messages")
    contents = [m["content"] for m in h.json()["messages"] if m["role"] == "assistant"]  # ← 剥一层
    assert contents and contents[-1] == "Hello"