from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
import subprocess
import sys
from contextlib import asynccontextmanager

from fastapi import HTTPException

from app.core.logging_config import logger
from app.api.v1 import crypto_metadata_endpoints
from app.db.base import Base
from app.db.session import SessionLocal, demo_mode, engine
from app.models.metadata_models import CryptoMetadata

@asynccontextmanager
async def lifespan(app):
    if demo_mode:
        Base.metadata.create_all(engine)
    yield


# --------------------------------------
# Instantiate FastAPI application
# --------------------------------------
app = FastAPI(
    title="Crypto Metadata API",
    description="An API and dashboard for managing cryptocurrency metadata",
    version="1.0.0",
    lifespan=lifespan
)

# --------------------------------------
# API Router
# --------------------------------------
app.include_router(crypto_metadata_endpoints.router)

# --------------------------------------
# Static files and Templates (for frontend)
# --------------------------------------
app.mount("/static", StaticFiles(directory="app/static"), name="static")
templates = Jinja2Templates(directory="app/templates")

# --------------------------------------
# Web UI route (dashboard)
# --------------------------------------
@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    with SessionLocal() as db:
        coins = db.query(CryptoMetadata).order_by(CryptoMetadata.market_cap_rank).all()
        return templates.TemplateResponse(request=request, name="index.html", context={"coins": coins, "demo_mode": demo_mode})

# --------------------------------------
# Refresh data endpoint (calls fetch script)
# --------------------------------------
@app.post("/refresh")
def refresh():
    if demo_mode:
        raise HTTPException(status_code=409, detail="Refresh is disabled in the local demo.")
    subprocess.run([sys.executable, "-m", "app.scripts.fetch_and_post_metadata"])
    return {"status": "ok"}

# --------------------------------------
# Optional API Health check route
# --------------------------------------
@app.get("/api/health", tags=["Health"])
def health():
    logger.info("Health check passed.")
    return {"status": "ok", "message": "Welcome to the Crypto Metadata API"}
