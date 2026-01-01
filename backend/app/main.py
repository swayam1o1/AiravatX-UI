from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes.battery import router as battery_router

# Create FastAPI app
app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
# Include battery router with /api prefix
app.include_router(battery_router, prefix="/api")
