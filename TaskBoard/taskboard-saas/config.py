"""Faktor III (Config): semua konfigurasi dibaca dari environment variable.

Tidak ada nilai konfigurasi yang di-hardcode di kode. Nilai default hanya
untuk development; di production nilainya diisi lewat environment host
(mis. variabel lingkungan EC2 / Elastic Beanstalk / container).
"""
import os
from dotenv import load_dotenv

# Muat file .env hanya untuk development lokal (file ini TIDAK di-commit).
load_dotenv()


class Config:
    APP_ENV = os.getenv("APP_ENV", "development")
    DEBUG = os.getenv("DEBUG", "false").lower() == "true"
    HOST = os.getenv("HOST", "127.0.0.1")
    PORT = int(os.getenv("PORT", "5000"))
    SECRET_KEY = os.getenv("SECRET_KEY", "dev-only-change-me")
    APP_NAME = os.getenv("APP_NAME", "TaskBoard")
    # Contoh backing service yang bisa diganti tanpa mengubah kode:
    DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///taskboard.db")
