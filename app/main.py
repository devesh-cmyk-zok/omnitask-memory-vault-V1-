from fastapi import FastAPI

from app.routers import auth
from app.routers import users
from app.routers import workspaces
from app.routers import tasks
from app.routers import memories

app = FastAPI()


app = FastAPI(
    title="OmniTask & Memory Vault API",
    description="A task management and persistent memory backend for JARVIS",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "OmniTask API is running!",
        "status": "online"
    }

app.include_router(auth.router)
app.include_router(users.router)
app.include_router(workspaces.router)
app.include_router(tasks.router)
app.include_router(memories.router)

@app.get("/")
def root():
    return {"message": "OmniTask & Memory Vault API is running"}