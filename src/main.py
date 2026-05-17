"""
EngAI — Asosiy kirish nuqtasi (8-bosqich: Docker & PostgreSQL moslashtirilgan)
"""
import os
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv

load_dotenv()

# To'g'rilangan mutloq importlar (src. qo'shimchasi bilan)
from src.database import create_tables
from src.api import auth, projects, ai, health

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Docker ishga tushganda jadvallarni avtomat yaratish
    await create_tables()
    yield

app = FastAPI(
    title="EngAI API",
    description="Muhandislar uchun sun'iy intellekt platformasi API tizimi",
    version="0.8.0",
    lifespan=lifespan
)

# CORS sozlamalari (Frontend ulanishi uchun)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Productionda buni aniq URL ga almashtirish kerak
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Routerni ulash
app.include_router(auth.router)
app.include_router(projects.router)
app.include_router(ai.router)
app.include_router(health.router)

@app.get("/")
async def root():
    return {
        "message": "EngAI API tizimiga xush kelibsiz!",
        "version": "0.8.0",
        "docs": "/docs"
    }
