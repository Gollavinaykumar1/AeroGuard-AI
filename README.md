# AeroGuard AI — Agentic Drone Security Analyst

A prototype for the FlytBase Agentic AI Engineer assignment. It processes **simulated textual video frames** and simulated drone telemetry, extracts structured observations, correlates events across time, raises deterministic security/safety alerts, indexes frames in SQLite, and exposes search and follow-up Q&A in a Streamlit dashboard.

> Scope honesty: the assignment explicitly permits text-described simulated frames. This prototype does not claim real computer vision or physical drone integration.

## Features
- Timestamped simulated telemetry and textual video frames.
- Object/activity extraction with frame and telemetry context.
- Explainable rules for nighttime people, restricted-zone vehicles, high altitude and loitering candidates.
- SQLite frame/event/alert storage and frame-level search.
- Overview dashboard, monitoring, timeline, alerts, frame explorer and follow-up Q&A.
- One-sentence sequence summary; optional Groq enhancement.
- Pytest test suite and engineering report.

## Run locally
```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
# Optional: copy .env.example to .env and set GROQ_API_KEY
streamlit run app.py
```
The app works without a Groq key.

## Tests
```bash
pytest -q
```

## Render
Create a new Render Web Service from this repository. Render can use `render.yaml`. Build: `pip install -r requirements.txt`; start: `streamlit run app.py --server.port $PORT --server.address 0.0.0.0`.

## Data and limitations
All included frames and telemetry are synthetic. The object extraction parses text descriptions; it is not a trained vision model. Sightings are frame-level observations, not proof of unique physical identity or uninterrupted presence. SQLite on free hosting may be ephemeral; use managed PostgreSQL or persistent storage for durable production history.

See `docs/ENGINEERING_REPORT.md`, `docs/FEATURE_SPEC.md`, `docs/REQUIREMENT_TRACEABILITY.md` and `docs/VIDEO_WALKTHROUGH.md`.
