import os

class Config:
    BACKEND_URL = os.getenv("HERMES_BACKEND_URL", "http://127.0.0.1:8888/api/v1/docker")
    TIMEOUT = float(os.getenv("HERMES_TIMEOUT", "15.0"))

config = Config()
