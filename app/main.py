from fastapi import FastAPI
from app.routes import users

# Creates the FastAPI application object
app = FastAPI(title="My Backend API")

# Register the users router — all routes in users.py
# will be accessible under /users/...
app.include_router(users.router, prefix="/users", tags=["users"])

@app.get("/")
def root():
    return {"message": "Hello! API is running."}