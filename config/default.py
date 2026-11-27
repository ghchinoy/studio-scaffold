"""Environment-backed default configuration for Gemini / Vertex AI."""

import os
from dataclasses import dataclass, field

from dotenv import load_dotenv

load_dotenv(override=True)


@dataclass
class Default:
    """Default Vertex AI and Gemini model configuration."""

    PROJECT_ID: str | None = field(default_factory=lambda: os.environ.get("PROJECT_ID"))
    LOCATION: str = field(
        default_factory=lambda: os.environ.get("LOCATION", "us-central1")
    )
    MODEL_ID: str = field(
        default_factory=lambda: os.environ.get("MODEL_ID", "gemini-2.5-flash")
    )
    INIT_VERTEX: bool = True
