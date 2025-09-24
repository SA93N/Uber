import sys
import os
sys.path.append(os.path.dirname(__file__))

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import database
import models
from routers import auth, orders, vehicles

models.Base.metadata.create_all(bind=database.engine)

app = FastAPI(title="Uber-like Platform API", version="1.0.0")

# Настройка CORS для frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # Для React dev server
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router, prefix="/auth", tags=["authentication"])
app.include_router(orders.router, prefix="/orders", tags=["orders"])
app.include_router(vehicles.router, prefix="/vehicles", tags=["vehicles"])

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

@app.get("/")
async def root():
    return {"message": "Welcome to Uber-like Platform API"}

@app.get("/health")
async def health_check():
    return {"status": "healthy"}