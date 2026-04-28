# app/services/trainer.py

def train():
    # VRP heuristic không cần training ML
    print("Training complete (heuristic mode)")
    return {"status": "trained"}