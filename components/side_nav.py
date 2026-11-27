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
"""Side navigation component and route/theme handlers."""

import logging
from collections.abc import Iterator

import mesop as me

from state.state import AppState
from styles.styles import (
    _FANCY_TEXT_GRADIENT,
    DEFAULT_MENU_STYLE,
    SIDENAV_MAX_WIDTH,
    SIDENAV_MIN_WIDTH,
)

logger = logging.getLogger(__name__)

page_json = [
    {"display": "Home", "icon": "home", "route": "/"},
    {"display": "Another", "icon": "looks_two", "route": "/another"},
    # {"display": "Gemini", "icon": "auto_awesome", "route": "/gemini"},
]

MENU_BOTTOM = me.Style(
    display="flex",
    flex_direction="column",
    position="absolute",
    bottom=8,
    align_content="left",
)


def on_sidenav_menu_click(e: me.ClickEvent) -> None:
    """Toggle the expanded/collapsed state of the side navigation."""
    del e  # Unused.
    state = me.state(AppState)
    state.sidenav_open = not state.sidenav_open


def navigate_to(e: me.ClickEvent) -> Iterator[None]:
    """Navigate to the page corresponding to the clicked menu item index."""
    s = me.state(AppState)
    idx = int(e.key)
    logger.debug("Side nav index clicked: %d", idx)
    if idx < 0 or idx >= len(page_json):
        logger.warning(
            "Requested page index %d is out of range (len=%d)",
            idx,
            len(page_json),
        )
        return
    page = page_json[idx]
    logger.debug("Navigating to: %s", page)
    s.current_page = page["route"]
    me.navigate(s.current_page)
    yield


@me.component
def sidenav(current_page: str = "") -> None:
    """Render the collapsible side navigation bar."""
    del current_page  # Unused.
    app_state = me.state(AppState)

    with me.sidenav(
        opened=True,
        style=me.Style(
            width=SIDENAV_MAX_WIDTH if app_state.sidenav_open else SIDENAV_MIN_WIDTH,
            background=me.theme_var("secondary-container"),
        ),
    ):
        with me.box(
            style=me.Style(
                margin=me.Margin(top=16, left=16, right=16, bottom=16),
                display="flex",
                flex_direction="column",
                gap=5,
            ),
        ):
            with me.box(
                style=me.Style(
                    display="flex",
                    flex_direction="row",
                    gap=5,
                    align_items="center",
                ),
            ):
                with me.content_button(
                    type="icon",
                    on_click=on_sidenav_menu_click,
                ):
                    with me.box():
                        with me.tooltip(message="Expand menu"):
                            me.icon(icon="menu")
                if app_state.sidenav_open:
                    me.text("STUDIO", style=_FANCY_TEXT_GRADIENT)
            me.box(style=me.Style(height=16))
            for idx, page in enumerate(page_json):
                menu_item(
                    idx, page["icon"], page["display"], not app_state.sidenav_open
                )
            with me.box(style=MENU_BOTTOM):
                theme_toggle_icon(
                    9,
                    "Theme",
                    not app_state.sidenav_open,
                )


def menu_item(
    key: int,
    icon: str,
    text: str,
    minimized: bool = True,
    content_style: me.Style = DEFAULT_MENU_STYLE,
) -> None:
    """Render a navigation menu item in minimized or expanded layout."""
    if minimized:
        with me.box(
            style=me.Style(
                display="flex",
                flex_direction="row",
                gap=5,
                align_items="center",
            ),
        ):
            with me.content_button(
                key=str(key),
                on_click=navigate_to,
                style=content_style,
                type="icon",
            ):
                with me.tooltip(message=text):
                    me.icon(icon=icon)
    else:
        with me.content_button(
            key=str(key),
            on_click=navigate_to,
            style=content_style,
        ):
            with me.box(
                style=me.Style(
                    display="flex",
                    flex_direction="row",
                    gap=5,
                    align_items="center",
                ),
            ):
                me.icon(icon=icon)
                me.text(text)


def toggle_theme(e: me.ClickEvent) -> None:
    """Toggle between light and dark theme modes."""
    del e  # Unused.
    s = me.state(AppState)
    if me.theme_brightness() == "light":
        me.set_theme_mode("dark")
        s.theme_mode = "dark"
    else:
        me.set_theme_mode("light")
        s.theme_mode = "light"


def theme_toggle_icon(key: int, text: str, minimized: bool = True) -> None:
    """Render the light/dark theme toggle button."""
    if minimized:
        with me.box(
            style=me.Style(
                display="flex",
                flex_direction="row",
                gap=5,
                align_items="center",
            ),
        ):
            with me.content_button(
                key=str(key),
                on_click=toggle_theme,
                type="icon",
            ):
                with me.tooltip(message=text):
                    me.icon(
                        "light_mode" if me.theme_brightness() == "dark" else "dark_mode"
                    )
    else:
        with me.content_button(
            key=str(key),
            on_click=toggle_theme,
        ):
            with me.box(
                style=me.Style(
                    display="flex",
                    flex_direction="row",
                    gap=5,
                    align_items="center",
                ),
            ):
                me.icon(
                    "light_mode" if me.theme_brightness() == "dark" else "dark_mode"
                )
                me.text(
                    "Light mode" if me.theme_brightness() == "dark" else "Dark mode"
                )
