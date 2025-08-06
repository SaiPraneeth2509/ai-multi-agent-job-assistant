import os
import json

PLAN_FILE = os.path.join(os.path.dirname(__file__), "planner_history.json")

def save_plan(steps):
    os.makedirs(os.path.dirname(PLAN_FILE), exist_ok=True)
    with open(PLAN_FILE, "w") as f:
        json.dump(steps, f, indent=2)

def load_plan():
    if os.path.exists(PLAN_FILE):
        with open(PLAN_FILE, "r") as f:
            return json.load(f)
    return []

def clear_plan():
    if os.path.exists(PLAN_FILE):
        os.remove(PLAN_FILE)
