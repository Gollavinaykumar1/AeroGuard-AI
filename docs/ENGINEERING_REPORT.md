# AeroGuard AI — Engineering Report
## 1. Overview
AeroGuard AI is a prototype Drone Security Analyst Agent. It consumes simulated drone telemetry and timestamped textual video-frame descriptions, extracts structured observations, indexes frames, correlates activity and raises explainable alerts.
## 2. Architecture
Simulated frame and telemetry sources feed a parser/association layer. Structured observations are persisted to SQLite. Deterministic rules evaluate altitude, restricted-zone vehicle, nighttime-person and multi-observation loitering conditions. Streamlit presents monitoring, events, alerts, search and Q&A.
## 3. Technology choices
- Python for rapid iteration and transparent rules.
- Streamlit for an interactive dashboard.
- SQLite and SQLAlchemy for relational frame/event/alert records.
- Pydantic for telemetry and frame validation.
- Pytest for repeatable tests.
- Optional Groq for a one-sentence summary and evidence-grounded Q&A; app works without a key.
## 4. Data and assumptions
The assignment permits simulated text-described frames. Object/activity extraction is keyword-assisted parsing, not a trained vision model. Dataset is synthetic and is not real security evidence.
## 5. Agent reasoning and indexing
Each frame is stored with timestamp, description, zone, extracted objects/activities and telemetry. Search supports text, object and zone filters. Repeated observations are treated as frame-level evidence, not proof of unique identity.
## 6. Alert rules
- High alert when altitude exceeds configured threshold.
- High alert when a vehicle is described in a restricted zone.
- Medium review alert for a person during configured nighttime hours.
- High review alert when repeated person observations in one zone span the configured loitering duration.
## 7. Demonstration scenarios
The synthetic dataset includes repeated blue Ford F150 observations, a person near the gate over multiple timestamps, a restricted-zone vehicle, nighttime person activity and an altitude excursion.
## 8. Testing
Local verification: `python -m pytest -q` — **7 passed**. Tests cover parsing, loitering threshold, altitude, restricted-zone vehicle and nighttime-person alerts. This is a unit-test suite, not a production load/security or real-video evaluation.
## 9. Limitations and scalability
No real video decoding, detector, drone SDK, streaming transport, production identity re-identification or guaranteed persistent free-host storage. Production evolution: asynchronous ingestion, message broker, object storage for video, managed PostgreSQL, vector search and labelled precision/recall evaluation.
## 10. AI tool usage
An AI assistant helped decompose the assignment, scaffold code, draft extraction/alert logic, propose tests and review documentation. The developer should explain their actual prompts, review decisions and workflow truthfully; do not claim experiments or tools not personally used.
