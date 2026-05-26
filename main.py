from fastapi import FastAPI
from routes import users

app = FastAPI(title="My API", version="1.0.0")

app.include_router(users.router, prefix="/api", tags=["Users"])

@app.get("/")
def root():
    return {"status": "API running"}