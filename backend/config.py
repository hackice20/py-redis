import os

class Config:
    HOST = os.getenv("HOST", "0.0.0.0")
    TCP_PORT = int(os.getenv("TCP_PORT", 6379))
    HTTP_PORT = int(os.getenv("HTTP_PORT", 8080))
    # Production flags
    DEBUG = os.getenv("DEBUG", "False").lower() == "true"
