# AtmoTwin 🌡️

**Digital Twin of an IoT Environmental Sensor Network**

A production-style digital twin system: virtual sensors stream environmental data, a predictive model mirrors expected behaviour, and the system automatically flags anomalies when reality diverges from the twin.

## Architecture

```
Sensor Simulator ──► FastAPI /ingest ──► InfluxDB
                                              │
                                        TwinEngine
                                        (predicts expected values)
                                              │
                                        Anomaly Detector
                                        (real vs twin divergence)
                                              │
                                         Grafana Dashboard
                                        (real + twin overlay)
```

## Quick start

```bash
# 1. Clone and enter the project
git clone <your-repo-url>
cd atmotwin

# 2. Create your .env from the example
cp .env.example .env
# Edit .env — at minimum change the passwords and token

# 3. Start everything
docker compose up --build

# 4. Open services
#   InfluxDB:  http://localhost:8086
#   Grafana:   http://localhost:3000  (admin / your GRAFANA_PASSWORD)
#   API docs:  http://localhost:8000/docs
```

## Project phases

| Phase | Focus | Key output |
|-------|-------|------------|
| P0 | Setup & architecture | This scaffold |
| P1 | Sensor simulator | `SensorSimulator` class with fault injection |
| P2 | Data pipeline | `POST /ingest` → InfluxDB |
| P3 | Digital twin model | `TwinEngine`, twin stream in InfluxDB |
| P4 | Anomaly detection | Z-score + Isolation Forest, anomaly events |
| P5 | FastAPI backend | Full REST API with OpenAPI docs |
| P6 | Grafana dashboard | Real vs twin overlay panels |
| P7 | Docker Compose | One-command full-stack launch |
| P8 | What-if engine | `POST /simulate` counterfactual scenarios |
| P9 | Portfolio polish | README, arch diagram, demo GIF |

## Tech stack

- **FastAPI** — REST API and data ingest
- **InfluxDB 2.x** — time-series storage (Flux query language)
- **Grafana** — live dashboards
- **scikit-learn** — twin predictive model + anomaly detection
- **Docker Compose** — orchestration

## What makes it a digital twin (not just a dashboard)?

A regular monitoring dashboard shows you what *is*. AtmoTwin also shows you what *should be* (the twin prediction) and lets you ask *what if* — running hypothetical scenarios against the twin model without touching real data. That's the defining capability.
