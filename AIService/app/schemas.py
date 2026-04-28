# app/schemas.py

from pydantic import BaseModel
from typing import List

class RouteRequest(BaseModel):
    points: List[List[float]]

class RouteResponse(BaseModel):
    route: List[int]
    total_distance: float