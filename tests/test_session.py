from zero_agentic.session import Session, load_jsonl, save_jsonl


def test_session_round_trip(tmp_path):
    session = Session(project_root=str(tmp_path))
    session.append("user_message", {"text": "hello"})
    session.append("assistant_message", {"text": "world"})
    target = tmp_path / "session.jsonl"
    save_jsonl(session, target)
    restored = load_jsonl(target)
    assert restored.session_id == session.session_id
    assert [event.kind for event in restored.events] == ["user_message", "assistant_message"]


def test_invalid_session_rejected(tmp_path):
    target = tmp_path / "invalid.jsonl"
    target.write_text('{"type":"event","data":{}}\n', encoding="utf-8")
    try:
        load_jsonl(target)
    except ValueError:
        return
    raise AssertionError("invalid session should fail")
