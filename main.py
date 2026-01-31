from dotenv import load_dotenv
load_dotenv()

from fastapi import FastAPI
from routers import users, tasks
from db import init_db


app = FastAPI()

# Create DB tables on startup
@app.on_event("startup")
def on_startup():
    init_db()

# Include the routers
app.include_router(users.router)
app.include_router(tasks.router)

@app.get("/")
async def root():
    return {"message": "Welcome to the Task API"}
