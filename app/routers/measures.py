from fastapi import APIRouter, Query
from datetime import datetime
from typing import List
from schemas import MeasureOut
from .. import crud

router = APIRouter(prefix="/measures", tags=["Measures"])

@router.get("/latest", response_model=List[MeasureOut])
def latest_values(
    start: datetime = Query(..., description="Start datetime (ISO 8601)"),
    end: datetime   = Query(..., description="End datetime (ISO 8601)")
):
    return crud.fetch_latest_values(start, end)

@router.get("/asof", response_model=List[MeasureOut])
def values_asof(
    start: datetime     = Query(..., description="Start datetime (ISO 8601)"),
    end: datetime       = Query(..., description="End datetime (ISO 8601)"),
    collected: datetime = Query(..., description="Collected snapshot datetime (ISO 8601)")
):
    return crud.fetch_values_asof(start, end, collected)
