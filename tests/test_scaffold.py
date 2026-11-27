"""Smoke and regression tests for Studio Scaffold."""

from types import SimpleNamespace

import pytest

import main
from components import side_nav
from config.default import Default
from pages import gemini2
from set_up.model_setup import ModelSetup
from state.state import AppState


def test_default_config_reads_environment(monkeypatch: pytest.MonkeyPatch) -> None:
    """Default reads PROJECT_ID, LOCATION, and MODEL_ID dynamically from env."""
    monkeypatch.setenv("PROJECT_ID", "demo-project")
    monkeypatch.setenv("LOCATION", "us-east1")
    monkeypatch.setenv("MODEL_ID", "gemini-2.5-flash")

    cfg = Default()

    assert cfg.PROJECT_ID == "demo-project"
    assert cfg.LOCATION == "us-east1"
    assert cfg.MODEL_ID == "gemini-2.5-flash"
    assert cfg.INIT_VERTEX is True


def test_default_config_fallback_values(monkeypatch: pytest.MonkeyPatch) -> None:
    """Default provides sensible fallback location and Gemini model ID."""
    monkeypatch.delenv("PROJECT_ID", raising=False)
    monkeypatch.delenv("LOCATION", raising=False)
    monkeypatch.delenv("MODEL_ID", raising=False)

    cfg = Default()

    assert cfg.PROJECT_ID is None
    assert cfg.LOCATION == "us-central1"
    assert cfg.MODEL_ID == "gemini-2.5-flash"


def test_model_setup_raises_when_project_missing(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """ModelSetup.init raises ValueError when PROJECT_ID is unset."""
    monkeypatch.delenv("PROJECT_ID", raising=False)

    with pytest.raises(ValueError, match="All parameters"):
        ModelSetup.init()


@pytest.mark.parametrize(
    "invalid_index",
    ["-1", str(len(side_nav.page_json)), "99"],
    ids=["negative", "exact_length_off_by_one", "large_out_of_bounds"],
)
def test_navigate_to_rejects_out_of_bounds_index(
    monkeypatch: pytest.MonkeyPatch,
    invalid_index: str,
) -> None:
    """navigate_to safely ignores negative and out-of-range page indices."""
    state = AppState()
    navigated: list[str] = []
    monkeypatch.setattr(side_nav.me, "state", lambda _cls: state)
    monkeypatch.setattr(side_nav.me, "navigate", navigated.append)

    event = SimpleNamespace(key=invalid_index)
    list(side_nav.navigate_to(event))

    assert navigated == []


def test_navigate_to_valid_index(monkeypatch: pytest.MonkeyPatch) -> None:
    """navigate_to updates AppState.current_page and triggers navigation."""
    state = AppState()
    navigated: list[str] = []
    monkeypatch.setattr(side_nav.me, "state", lambda _cls: state)
    monkeypatch.setattr(side_nav.me, "navigate", navigated.append)

    event = SimpleNamespace(key="1")
    list(side_nav.navigate_to(event))

    assert state.current_page == "/another"
    assert navigated == ["/another"]


def test_gemini_clear_greeting_resets_to_empty_string(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """clear_greeting_and_refresh resets greeting to '' before refreshing."""
    state = AppState(name="Ada", greeting="stale")
    seen_before_call: list[str] = []

    def fake_say(name: str) -> str:
        seen_before_call.append(state.greeting)
        state.greeting = f"Hello {name}!"
        return state.greeting

    monkeypatch.setattr(gemini2.me, "state", lambda _cls: state)
    monkeypatch.setattr(gemini2, "say_something_nice", fake_say)

    gemini2.clear_greeting_and_refresh(SimpleNamespace())

    assert seen_before_call == [""]
    assert state.greeting == "Hello Ada!"


def test_main_module_exposes_mesop_and_pages() -> None:
    """Main module exports mesop module (`me`) for Gunicorn and defines routes."""
    assert hasattr(main, "me")
    assert callable(main.home_page)
    assert callable(main.another_page)
