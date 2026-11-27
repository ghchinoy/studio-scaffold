"""Vertex AI Google GenAI client setup helpers."""

import logging

from dotenv import load_dotenv
from google import genai

from config.default import Default

load_dotenv(override=True)

logger = logging.getLogger(__name__)


def init_model(
    project_id: str | None = None,
    location: str | None = None,
    model_id: str | None = None,
) -> tuple[genai.Client, str]:
    """Initialize a Google GenAI client and resolve the target model ID.

    Args:
        project_id: Google Cloud project ID; falls back to Default.PROJECT_ID.
        location: Vertex AI region; falls back to Default.LOCATION.
        model_id: Gemini model identifier; falls back to Default.MODEL_ID.

    Returns:
        A tuple of (genai.Client, resolved model_id).

    Raises:
        ValueError: If any required parameter resolves to None or empty.
    """
    config = Default()
    resolved_project = project_id or config.PROJECT_ID
    resolved_location = location or config.LOCATION
    resolved_model = model_id or config.MODEL_ID

    if not all([resolved_project, resolved_location, resolved_model]):
        raise ValueError("All parameters (project_id, location, model_id) must be set.")

    logger.info(
        "Initializing GenAI client for project %s in %s",
        resolved_project,
        resolved_location,
    )
    client = genai.Client(
        vertexai=config.INIT_VERTEX,
        project=resolved_project,
        location=resolved_location,
    )
    return client, resolved_model


class ModelSetup:
    """Namespace wrapper kept for backwards-compatible ModelSetup.init() calls."""

    @staticmethod
    def init(
        project_id: str | None = None,
        location: str | None = None,
        model_id: str | None = None,
    ) -> tuple[genai.Client, str]:
        """Initialize the GenAI client and model ID."""
        return init_model(
            project_id=project_id,
            location=location,
            model_id=model_id,
        )
