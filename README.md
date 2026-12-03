# AeroGuard AI — Agentic Drone Security Analyst

A prototype for the FlytBase Agentic AI Engineer assignment. It processes simulated textual video frames and simulated drone telemetry, extracts structured observations, correlates events across time, raises deterministic security/safety alerts, indexes frames in SQLite, and exposes search and follow-up Q&A in a Streamlit dashboard.

> Scope honesty: the assignment permits text-described simulated frames. This prototype does not claim real computer vision or physical-drone integration.

## Features
- Simulated telemetry: timestamp, drone ID, GPS, altitude, speed, zone and status.
- Timestamped simulated frame descriptions.
- Structured object/activity observations with frame and telemetry context.
- Deterministic alerts: loitering candidate, restricted-zone vehicle, nighttime person and altitude threshold.
- SQLite frame/event/alert index with object, time, zone and text search.
- Evidence-grounded Q&A and one-sentence video summary; optional Groq enhancement.
- Streamlit dashboard, pytest tests, engineering report and walkthrough script.

## Run locally
Python 3.10+ recommended.
```bash
python -m venv .venv
pip install -r requirements.txt
cp .env.example .env
streamlit run app.py
```
The app works without a Groq key. Set `GROQ_API_KEY` in `.env` to enable LLM summaries and grounded Q&A. Never commit `.env`.

## Tests
```bash
pytest -q
```

## Render
A `render.yaml` Blueprint is included. Connect this repository in Render, select the Blueprint, and deploy. Add `GROQ_API_KEY` as a secret environment variable if desired. Open the public URL in a private browser window and test the dashboard before submission.

## Limitations
This is a simulated-text prototype, not live video analytics. Object extraction uses keyword-assisted parsing, not a trained detector. Repeated sightings are not proof of unique identity. Alerts require site-specific calibration. SQLite on ephemeral hosting may not retain data across restarts; use persistent storage or managed PostgreSQL for production.
