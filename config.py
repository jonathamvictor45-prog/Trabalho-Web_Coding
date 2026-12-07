"""Copie este arquivo para backend/config.py. O criar_banco.py pergunta a senha na 1a vez."""
import os

DATABASE_URL = os.environ.get(
    "DATABASE_URL",
    "postgresql://postgres:3441@localhost:5432/nassau",
)
