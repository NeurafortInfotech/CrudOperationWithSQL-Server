from fastapi import FastAPI, Query
import pyodbc
from typing import List, Dict  
from db import get_connection 

app = FastAPI()

@app.get("/collecteddatetime")
def collecteddatetime(start: str, end: str, collected: str) -> List[Dict]:
    conn = get_connection()
    cursor = conn.cursor()
    query = """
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
        ORDER BY m1.NodeID, m1.TargetTimestamp
    """
    cursor.execute(query, start, end, collected)
    results = [
        {
            "NodeID": r[0], 
            "TargetTimestamp": str(r[1]), 
            "Value": r[2],
            "CollectedTimestamp": str(r[3])
        } 
        for r in cursor.fetchall()
    ]
    return results
