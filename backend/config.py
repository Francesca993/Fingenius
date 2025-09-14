#!/usr/bin/env python3
"""
Configuration file for Finge Backend
"""

import os

# Financial Modeling Prep API Configuration
FMP_API_KEY = "ykRnXjSJBVvoS9hyGf8WQSdlm1Gla3Sf"

# Server Configuration
HOST = "0.0.0.0"
PORT = 8000

# Development Settings
DEBUG = True
RELOAD = True

# CORS Configuration
CORS_ORIGINS = [
    "http://localhost:3000",
    "http://localhost:5173",
    "http://localhost:8080"
]

def get_api_key():
    """Get API key from environment variable or config"""
    return os.getenv("FMP_API_KEY", FMP_API_KEY)

def get_host():
    """Get host from environment variable or config"""
    return os.getenv("HOST", HOST)

def get_port():
    """Get port from environment variable or config"""
    return int(os.getenv("PORT", PORT))
