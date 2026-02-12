from __future__ import annotations

import importlib
import types

import pytest

component = importlib.import_module("st_ui_kit.text_input_action")


class _SessionState(dict):
    pass


def test_on_click_invoked_when_clicked_increases(monkeypatch):
    session_state = _SessionState()

    # Patch streamlit module used inside the component.
    fake_st = types.SimpleNamespace(session_state=session_state)
    monkeypatch.setattr(component, "st", fake_st)

    call_count = {"n": 0}
    received = {"value": None}

    def on_click(value: str | None = None):
        call_count["n"] += 1
        received["value"] = value

    # First call: clicked=0, should not invoke
    monkeypatch.setattr(
        component,
        "_component_func",
        lambda **kwargs: {"text": "abc", "clicked": 0, "triggered_by": None, "trigger_key": None},
    )
    r1 = component.text_input_action(key="k", on_click=on_click)
    assert r1.value == "abc"
    assert r1.clicked is False
    assert r1.clicked_count == 0
    assert r1.triggered_by is None
    assert r1.trigger_key is None
    assert call_count["n"] == 0
    assert received["value"] is None

    # Second call: clicked increases to 1, should invoke once
    monkeypatch.setattr(
        component,
        "_component_func",
        lambda **kwargs: {
            "text": "abcd",
            "clicked": 1,
            "triggered_by": "shortcut",
            "trigger_key": "Meta+Enter",
        },
    )
    r2 = component.text_input_action(
        key="k",
        on_click=on_click,
    )
    assert r2.value == "abcd"
    assert r2.clicked is True
    assert r2.clicked_count == 1
    assert r2.triggered_by == "shortcut"
    assert r2.trigger_key == "Meta+Enter"
    assert call_count["n"] == 1
    assert received["value"] == "abcd"

    # Third call: clicked unchanged, should not invoke
    monkeypatch.setattr(
        component,
        "_component_func",
        lambda **kwargs: {"text": "abcde", "clicked": 1, "triggered_by": None, "trigger_key": None},
    )
    r3 = component.text_input_action(key="k", on_click=on_click)
    assert r3.value == "abcde"
    assert r3.clicked is False
    assert r3.clicked_count == 1
    assert r3.triggered_by is None
    assert r3.trigger_key is None
    assert call_count["n"] == 1


def test_no_key_does_not_track_click_state(monkeypatch):
    session_state = _SessionState()
    fake_st = types.SimpleNamespace(session_state=session_state)
    monkeypatch.setattr(component, "st", fake_st)

    called = {"n": 0}

    def on_click():
        called["n"] += 1

    monkeypatch.setattr(
        component,
        "_component_func",
        lambda **kwargs: {"text": "x", "clicked": 10, "triggered_by": "icon", "trigger_key": None},
    )

    # Without key, on_click should never be called (no state tracking).
    r = component.text_input_action(key=None, on_click=on_click)
    assert r.value == "x"
    assert r.clicked is False
    assert r.clicked_count == 10
    assert r.triggered_by is None
    assert r.trigger_key is None
    assert called["n"] == 0


def test_emit_on_input_args_are_passed_to_component(monkeypatch):
    session_state = _SessionState()
    fake_st = types.SimpleNamespace(session_state=session_state)
    monkeypatch.setattr(component, "st", fake_st)

    captured: dict[str, object] = {}

    def fake_component_func(**kwargs):
        captured.update(kwargs)
        return {"text": "x", "clicked": 0}

    monkeypatch.setattr(component, "_component_func", fake_component_func)

    component.text_input_action(
        key="k",
        emit_on_input=True,
        input_debounce_ms=250,
    )

    assert captured["emit_on_input"] is True
    assert captured["input_debounce_ms"] == 250
