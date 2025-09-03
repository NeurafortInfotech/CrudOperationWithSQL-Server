# app/crud.py
from datetime import datetime
from typing import List, Dict, Any
import pyodbc
from .db import get_connection

def fetch_latest_values(start: datetime, end: datetime) -> List[Dict[str, Any]]:
    """
    For each NodeID + TargetTimestamp in range, return the latest (max) CollectedTimestamp value.
    """
    sql = """
        SELECT m1.NodeID, m1.TargetTimestamp, m1.Value, m1.CollectedTimestamp
        FROM Measures m1
        WHERE m1.TargetTimestamp BETWEEN ? AND ?
          AND m1.CollectedTimestamp = (
              SELECT MAX(m2.CollectedTimestamp)
              FROM Measures m2
              WHERE m2.NodeID = m1.NodeID
                AND m2.TargetTimestamp = m1.TargetTimestamp
          )
        ORDER BY m1.NodeID, m1.TargetTimestamp;
    """
    with get_connection() as conn:
        cur = conn.cursor()
        cur.execute(sql, start, end)
        rows = cur.fetchall()
    return [
        {
            "NodeID": r[0],
            "TargetTimestamp": r[1],
            "Value": float(r[2]),
            "CollectedTimestamp": r[3],
        } for r in rows
    ]

def fetch_values_asof(start: datetime, end: datetime, collected: datetime) -> List[Dict[str, Any]]:
    """
    Snapshot as-of 'collected': for each NodeID + TargetTimestamp in range,
    return the latest CollectedTimestamp <= collected.
    """
    sql = """
        SELECT m1.NodeID, m1.TargetTimestamp, m1.Value, m1.CollectedTimestamp
        FROM Measures m1
        WHERE m1.TargetTimestamp BETWEEN ? AND ?
          AND m1.CollectedTimestamp = (
              SELECT MAX(m2.CollectedTimestamp)
              FROM Measures m2
              WHERE m2.NodeID = m1.NodeID
                AND m2.TargetTimestamp = m1.TargetTimestamp
                AND m2.CollectedTimestamp <= ?
          )
        ORDER BY m1.NodeID, m1.TargetTimestamp;
    """
    with get_connection() as conn:
        cur = conn.cursor()
        cur.execute(sql, start, end, collected)
        rows = cur.fetchall()
    return [
        {
            "NodeID": r[0],
            "TargetTimestamp": r[1],
            "Value": float(r[2]),
            "CollectedTimestamp": r[3],
        } for r in rows
    ]
