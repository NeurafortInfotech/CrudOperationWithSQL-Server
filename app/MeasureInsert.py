import pyodbc
import datetime
import random
from db import get_connection

conn = get_connection()
cursor = conn.cursor()

cursor.execute("SELECT NodeID FROM GridNodes")
nodes = [row[0] for row in cursor.fetchall()]

start = datetime.datetime.now()
end = start + datetime.timedelta(days=7)
for node_id in nodes:
    target_time = start
    while target_time < end:
        
        for hour in range(2):  
            collected_time = datetime.datetime.now() + datetime.timedelta(hours=hour)
            value = random.uniform(90, 110)
            cursor.execute("""
                INSERT INTO Measures (NodeID, TargetTimestamp, CollectedTimestamp, Value)
                VALUES (?, ?, ?, ?)
            """, node_id, target_time, collected_time, value)
        target_time += datetime.timedelta(hours=1)

conn.commit()
cursor.close()
conn.close()    