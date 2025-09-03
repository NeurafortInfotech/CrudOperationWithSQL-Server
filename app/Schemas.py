from datetime import datetime
from pydantic import BaseModel

class MeasureOut(BaseModel):
    NodeID: int
    TargetTimestamp: datetime
    Value: float
    CollectedTimestamp: datetime