from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from backend.src.api import calculate

app = FastAPI(title="Classic Calculator API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["POST", "OPTIONS"],
    allow_headers=["*"],
)

app.include_router(calculate.router)
