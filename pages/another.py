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
"""Secondary example page demonstrating shared AppState."""

import mesop as me

from components.header import header
from components.page_scaffold import page_frame, page_scaffold
from state.state import AppState


def another_content(app_state: AppState) -> None:
    """Render the secondary page content."""
    with page_scaffold():  # pylint: disable=not-context-manager
        with page_frame():
            header("Another Page", "looks_two")
            me.text(f"Hello, {app_state.name}!")
