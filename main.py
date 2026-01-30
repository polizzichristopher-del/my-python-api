from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:4200"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# A simple list to act as our "database"
tasks = [
    {"id": 1, "title": "Learn FastAPI", "status": "Completed"},
    {"id": 2, "title": "Connect Angular", "status": "In Progress"},
    {"id": 3, "title": "Build AI Model", "status": "Pending"},
]

@app.get("/api/tasks")
def get_tasks():
    return tasks
