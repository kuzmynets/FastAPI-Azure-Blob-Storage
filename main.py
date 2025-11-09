from fastapi import FastAPI
from storage.router import router as storage_router

app = FastAPI(title="FastAPI + Azure Blob Storage")
app.include_router(storage_router)
