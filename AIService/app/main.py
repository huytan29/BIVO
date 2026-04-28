# app/main.py

from fastapi import FastAPI
from app.schemas import RouteRequest
from app.services.vrp import VRPSolver
from app.services.trainer import train

app = FastAPI(title="AI VRP Service")

# ----------------------------
# HEALTH CHECK
# ----------------------------
@app.get("/")
def root():
    return {"message": "AI Service is running"}

# ----------------------------
# TRAIN
# ----------------------------
@app.post("/train")
def train_model():
    return train()

# ----------------------------
# OPTIMIZE ROUTE
# ----------------------------
@app.post("/optimize-route")
def optimize_route(req: RouteRequest):
    solver = VRPSolver(req.points)
    result = solver.solve_nearest_neighbor()

    return result