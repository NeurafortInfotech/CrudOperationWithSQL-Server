# app/main.py
from fastapi import FastAPI
from .routers import measures

app = FastAPI(
    title="Grid Measures API",
    version="1.0",
    description="APIs for latest and as-of timeseries values with evolution support"
)

app.include_router(measures.router)
