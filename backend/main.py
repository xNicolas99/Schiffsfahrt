from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings
from app.core.database import Base, engine, SessionLocal
from app.core.init_db import init_db
from app.api.routers import health, auth, docker_routes, settings as settings_router, smtp as smtp_router
from app.core.middleware import ProxyMiddleware
from app.core.watchtower import start_scheduler
from app.core.docker_events import listen_for_docker_events
import asyncio

Base.metadata.create_all(bind=engine)

db = SessionLocal()
try:
    init_db(db)
finally:
    db.close()

app = FastAPI(title=settings.PROJECT_NAME)

@app.on_event('startup')
def startup_event():
    start_scheduler()
    asyncio.create_task(listen_for_docker_events())

app.add_middleware(ProxyMiddleware)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(health.router, prefix=settings.API_V1_STR, tags=["health"])
app.include_router(auth.router, prefix=f"{settings.API_V1_STR}/auth", tags=["auth"])
app.include_router(docker_routes.router, prefix=f"{settings.API_V1_STR}/docker", tags=["docker"])
app.include_router(settings_router.router, prefix=f"{settings.API_V1_STR}/settings", tags=["settings"])
app.include_router(smtp_router.router, prefix=f"{settings.API_V1_STR}/smtp", tags=["smtp"])

@app.get("/")
def root():
    return {"message": "YachtPlus V2 API is running"}

if os.path.exists('backend/static'):
    app.mount('/', StaticFiles(directory='backend/static', html=True), name='static')
