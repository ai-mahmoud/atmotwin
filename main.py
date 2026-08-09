"""
AtmoTwin — FastAPI Backend
Phase 0 skeleton: health check only.
Routers are added phase by phase:
  Phase 2 → routers/ingest.py
  Phase 3 → routers/twin.py
  Phase 4 → routers/anomalies.py
  Phase 5 → routers/simulate.py
"""

from fastapi import FastAPI
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    influx_url: str = "http://localhost:8086"
    influx_token: str = ""
    influx_org: str = "atmotwin"
    influx_bucket: str = "sensors"

    class Config:
        env_file = ".env"
        # docker-compose.yml's .env also carries InfluxDB/Grafana/simulator
        # vars (INFLUX_USER, GRAFANA_PASSWORD, EMIT_INTERVAL_S, ...) that
        # this Settings class doesn't declare — ignore rather than reject
        # them, or Settings() throws on every real .env and the API
        # container never starts.
        extra = "ignore"


settings = Settings()

app = FastAPI(
    title="AtmoTwin API",
    description="Digital Twin of an IoT Environmental Sensor Network",
    version="0.1.0",
)


@app.get("/health")
def health():
    """Phase 0 — confirms the API container is alive."""
    return {"status": "ok", "phase": 0}


# ── Routers added progressively ───────────────
# from routers.ingest    import router as ingest_router    # Phase 2
# from routers.twin      import router as twin_router      # Phase 3
# from routers.anomalies import router as anomaly_router   # Phase 4
# from routers.simulate  import router as simulate_router  # Phase 5
#
# app.include_router(ingest_router,   prefix="/ingest",    tags=["ingest"])
# app.include_router(twin_router,     prefix="/twin",      tags=["twin"])
# app.include_router(anomaly_router,  prefix="/anomalies", tags=["anomalies"])
# app.include_router(simulate_router, prefix="/simulate",  tags=["simulate"])
