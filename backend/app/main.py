from fastapi import FastAPI
from . import models
from .database import engine
from .routers import users, projects, tasks  # <--- Update imports

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Task Management System API")

# <--- Add these router lines --->
app.include_router(users.router)
app.include_router(projects.router)
app.include_router(tasks.router)

@app.get("/")
def root():
    return {"message": "Backend is fully wired up! 🚀"}