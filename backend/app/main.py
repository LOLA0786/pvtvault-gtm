from fastapi import FastAPI
from app.api.routes import router
from app.core.database import db

app = FastAPI(
    title="PrivateVault GTM",
    version="0.1.0"
)

@app.on_event("startup")
async def startup():
    await db.connect()
    print("database connected")

@app.on_event("shutdown")
async def shutdown():
    await db.disconnect()
    print("database disconnected")

app.include_router(router)

@app.get("/")
async def root():
    return {
        "status": "running",
        "product": "PrivateVault GTM"
    }
