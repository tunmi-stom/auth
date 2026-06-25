from fastapi import FastAPI
from app.routers import auth

app = FastAPI(
    title="Auth System with FastAPI",
    version="1.0.0",
)
app.include_router(auth.router)

@app.get("/")
async def root():
    return {"message": "Auth System with FastAPI! - by: @tunmi_stom"}