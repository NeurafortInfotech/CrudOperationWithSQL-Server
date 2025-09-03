from fastapi import FastAPI, Query
import pyodbc
from typing import List, Dict   
from db import get_connection

app = FastAPI()

@app.get("/latestvaluesintimerange")
def latestvaluesintimerange(start: str = Query(...), end: str = Query(...)) -> List[Dict]:
    conn = get_connection()
    cursor = conn.cursor()
    query = """
        SELECT NodeID, TargetTimestamp, Value
        FROM Measures m1
        WHERE TargetTimestamp BETWEEN ? AND ?
        AND CollectedTimestamp = (
            SELECT MAX(CollectedTimestamp)
            FROM Measures m2
            WHERE m2.NodeID = m1.NodeID
            AND m2.TargetTimestamp = m1.TargetTimestamp
        )
    """
    cursor.execute(query, start, end)
    results = [{"NodeID": r[0], "TargetTimestamp": str(r[1]), "Value": r[2]} for r in cursor.fetchall()]
    return results