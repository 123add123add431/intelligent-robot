import pytest

@pytest.fixture
def mock_llm(monkeypatch):
    import main
    async def fake(messages, *a, **k):
        return "MOCK_REPLY"
    monkeypatch.setattr(main, "call_llm", fake)

def test_chat_returns_reply_and_persists(client, mock_llm):
    r = client.post("/chat", json={"session_id": "web1", "message": "你好", "action": "chat"})
    assert r.status_code == 200
    assert r.json()["reply"] == "MOCK_REPLY"
    h = client.get("/sessions/web1/messages")
    assert h.status_code == 200
    assert [m["role"] for m in h.json()["messages"]] == ["user", "assistant"]   # ← 剥一层

def test_sessions_create_list_delete(client, mock_llm):
    sid = client.post("/sessions").json()["session_id"]
    data = client.get("/sessions").json()
    assert sid in [s["session_id"] for s in data["sessions"]]                  # ← 取列表再判
    assert client.delete(f"/sessions/{sid}").status_code == 200
    data2 = client.get("/sessions").json()
    assert sid not in [s["session_id"] for s in data2["sessions"]]