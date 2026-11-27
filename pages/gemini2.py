# Copyright 2024 Google LLC
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.
"""Optional Gemini page powered by the Google GenAI SDK."""

import logging
from functools import lru_cache

import mesop as me
from google import genai
from google.genai.types import GenerateContentConfig
from tenacity import (
    retry,
    retry_if_exception_type,
    stop_after_attempt,
    wait_exponential,
)

from components.header import header
from set_up.model_setup import ModelSetup
from state.state import AppState

logger = logging.getLogger(__name__)


@lru_cache(maxsize=1)
def _get_client_and_model() -> tuple[genai.Client, str]:
    """Lazily initialize and cache the Vertex AI GenAI client and model ID."""
    return ModelSetup.init()


@retry(
    wait=wait_exponential(multiplier=1, min=1, max=10),
    stop=stop_after_attempt(3),
    retry=retry_if_exception_type(Exception),
    reraise=True,
)
def say_something_nice(name: str) -> str:
    """Generate a friendly greeting for the given name using Gemini."""
    app_state = me.state(AppState)
    if app_state.greeting:
        return app_state.greeting

    client, model_id = _get_client_and_model()
    prompt = (
        f"Say something nice about {name}; they are testing you, Gemini, and "
        "you appreciate this! Please make it a few sentences. You may address "
        "them by name."
    )
    try:
        response = client.models.generate_content(
            model=model_id,
            contents=prompt,
            config=GenerateContentConfig(
                response_modalities=["TEXT"],
            ),
        )
        greeting = response.text or ""
        app_state.greeting = greeting
        logger.debug("Generated greeting: %s", greeting)
        return greeting
    except Exception:
        logger.exception("Error generating greeting from Gemini.")
        raise


def clear_greeting_and_refresh(e: me.ClickEvent) -> None:
    """Clear the cached greeting and request a fresh response."""
    del e  # Unused.
    app_state = me.state(AppState)
    app_state.greeting = ""
    say_something_nice(app_state.name)


def gemini_page_content(app_state: AppState) -> None:
    """Render the Gemini page content."""
    with me.box(
        style=me.Style(
            display="flex",
            flex_direction="column",
            height="100%",
        ),
    ):
        with me.box(
            style=me.Style(
                background=me.theme_var("background"),
                height="100%",
                overflow_y="scroll",
                margin=me.Margin(bottom=20),
            )
        ):
            with me.box(
                style=me.Style(
                    background=me.theme_var("background"),
                    padding=me.Padding(top=24, left=24, right=24, bottom=24),
                    display="flex",
                    flex_direction="column",
                )
            ):
                header("Gemini", "auto_awesome")

                with me.box(
                    on_click=clear_greeting_and_refresh,
                ):
                    me.text(f"Hello, {app_state.name}!")

                me.box(style=me.Style(height=16))

                me.text(say_something_nice(app_state.name))
