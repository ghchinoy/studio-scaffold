# Studio Scaffold for Mesop

> [!WARNING]
> **Maintenance Mode:** [Mesop](https://mesop-dev.github.io/mesop/) is deprecated and in maintenance mode. This scaffold remains available as a reference for existing Mesop applications, but is not recommended for new projects.
>
> **Migrating off Mesop?** Use the [`mesop-to-lit` Agent Skill](https://github.com/GoogleCloudPlatform/genmedia-creative-studio/tree/main/experiments/mesop-to-lit-skill) to assess and port Mesop apps (including apps built from this scaffold) to **FastAPI + Lit + Vite + Web Awesome** (or Material 3).

A starter scaffold for multi-page, Studio-style web apps built with [Mesop](https://mesop-dev.github.io/mesop/) and Python.

It demonstrates a clean layout pattern with:

- Shared application state (`AppState`) alongside per-page local state (`PageState`)
- Reusable Mesop custom components for a collapsible side navigation bar, header, and page frame
- Light/dark theme toggling and an optional [Google GenAI](https://googleapis.github.io/python-genai/) Gemini page

![Studio Scaffold walkthrough](./assets/example.gif)

## Quick Start

### Prerequisites

- Python **3.13+** (see `.python-version`)
- [uv](https://docs.astral.sh/uv/) for dependency and virtual environment management

### Install and Run

```bash
git clone https://github.com/ghchinoy/studio-scaffold.git
cd studio-scaffold
uv sync
uv run mesop main.py
```

Open `http://localhost:32123` in your browser to explore the app.

> Prefer plain `pip`? Create a Python 3.13+ virtualenv and run `pip install -r requirements.txt && mesop main.py`.

## Open in Firebase Studio (née Project IDX)

Launch a preconfigured cloud workspace directly in [Firebase Studio](https://studio.firebase.google.com/):

<a href="https://studio.firebase.google.com/new?template=https%3A%2F%2Fgithub.com%2Fghchinoy%2Fstudio-scaffold">
  <picture>
    <source
      media="(prefers-color-scheme: dark)"
      srcset="https://cdn.firebasestudio.dev/btn/open_dark_32@2x.png">
    <source
      media="(prefers-color-scheme: light)"
      srcset="https://cdn.firebasestudio.dev/btn/open_light_32@2x.png">
    <img
      height="32"
      alt="Open in Firebase Studio"
      src="https://cdn.firebasestudio.dev/btn/open_purple_32@2x.png">
  </picture>
</a>

## Enable the Optional Gemini Page

This scaffold ships with two pages active (`Home` and `Another`) and a third page powered by Vertex AI / Gemini commented out.

### 1. Authenticate and Configure `.env`

Authenticate with Google Cloud Application Default Credentials:

```bash
gcloud auth application-default login
```

Create a `.env` file in the repository root (obtain your project ID via `gcloud config get project`):

```dotenv
PROJECT_ID=YOUR_PROJECT_ID
LOCATION=us-central1
MODEL_ID=gemini-2.5-flash
```

### 2. Uncomment the Route and Navigation Entry

1. In `main.py`, uncomment:
   - Line 23: `# from pages.gemini2 import gemini_page_content`
   - Lines 54–63: the `@me.page(path="/gemini", ...)` definition for `gemini_page`
2. In `components/side_nav.py`, uncomment:
   - Line 34: `# {"display": "Gemini", "icon": "auto_awesome", "route": "/gemini"},`

## Local Development & Testing

```bash
# Run lint and format checks
uv run ruff check .
uv run ruff format --check .

# Run the test suite
uv run pytest

# Regenerate requirements.txt after updating pyproject.toml / uv.lock
uv export --no-dev --no-hashes --format requirements-txt -o requirements.txt
```

## Production & Deployment

A `Procfile` is included for Cloud Run / Buildpacks / Gunicorn deployments:

```bash
uv run gunicorn --bind :8080 main:me
```

For Firebase Studio template bootstrapping, see `.idx/dev.nix`, `idx-template.json`, and `devserver.sh`.

## Contributing

Contributions are welcome via GitHub pull requests. Please review [CONTRIBUTING.md](CONTRIBUTING.md) (including the Google CLA and community guidelines) before opening a PR, and make sure `uv run ruff check .` and `uv run pytest` pass.

## License

Licensed under the Apache License, Version 2.0. See [LICENSE](LICENSE) for details.

## Disclaimer

This is not an official Google project.
